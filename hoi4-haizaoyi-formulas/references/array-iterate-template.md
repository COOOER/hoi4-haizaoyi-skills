# 数组遍历打印模板

来源：黑白平行制作 - 灵钢协奏曲组

用途：在游戏里把数组内容逐行打印出来（调试/可视化用），通过脚本化本地化递归实现。

---

## 文件结构

```
common/
  scripted_localisation/TST.txt   # 脚本本地化递归循环
  decisions/TST.txt               # 测试决议（显示打印结果）
  on_actions/_startup_on_actions.txt  # 开局创建数组
localisation/test_l_simp_chinese.yml  # 本地化
```

---

## 1. 开局创建数组（on_actions）

```pdx
on_actions = {
  on_startup = {
    effect = {
      every_country = {
        add_to_array = { global.Test_Arr = THIS.id }
      }
    }
  }
}
```

---

## 2. 脚本本地化递归循环（scripted_localisation）

```pdx
# 入口：检查数组是否为空，初始化循环变量
defined_text = {
    name = GET_your_arr_looper_starter
    text = {
        trigger = {
            check_variable = { Global.Test_Arr^num > 0 }
            set_temp_variable = { temp_looper = -1 }
        }
        localization_key = "[GET_your_arr_looper]"
    }
    text = {
        localization_key = ""
    }
}

# 递归循环：每轮输出一个数组元素
defined_text = {
    name = GET_your_arr_looper
    text = {
        trigger = {
            set_temp_variable = { temp_max = Global.Test_Arr^num }
            subtract_from_temp_variable = { temp_max = 1 }
            check_variable = { temp_looper < temp_max }
            add_to_temp_variable = { temp_looper = 1 }
        }
        localization_key = GET_your_arr_looper_1
    }
    text = {
        localization_key = GET_your_arr_looper_0
    }
}
```

关键：`Global.Test_Arr^num` 获取数组长度，`temp_looper` 是循环计数器。

---

## 3. 科技效果调用示例

```pdx
technologies = {
    test_tech_effect = {
        allow = { always = no }
        on_research_complete = {
            custom_effect_tooltip = TST_decision_tt
        }
        ai_will_do = { factor = 0 }
    }
}
```

---

## 核心思路

1. 用 `add_to_array` 往全局数组里塞数据
2. 脚本化本地化用 `set_temp_variable` 维护循环计数器
3. `check_variable` 判断是否继续循环
4. 每次循环输出一个元素，直到计数器到达数组长度
