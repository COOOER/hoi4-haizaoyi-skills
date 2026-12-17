# 省份类型（State Category）

`state_category` 在 `history/states/xxx.txt` 里定义，影响省份的建筑槽位、工厂容量、可建造建筑等。

## 类型列表

| 类型key | 中文名 | 说明 |
|---------|--------|------|
| `wasteland` | 荒漠 | 不可用，无建筑 |
| `city` | 城镇地区 | 基础城市 |
| `large_city` | 密集城镇地区 | 较大城市 |
| `metropolis` | 大城市地区 | 大都市 |
| `megalopolis` | 大都市地区 | 超大城市（东京、纽约等） |
| `town` | 发达乡村地区 | 半开发 |
| `large_town` | 稀疏城镇地区 | 小城镇 |
| `rural` | 乡村地区 | 农村 |
| `enclave` | 飞地 | 特殊 |
| `small_island` | 小岛 | 小岛 |
| `tiny_island` | 极小岛屿 | 极小岛 |
| `large_island` | 大型岛屿 | 大岛 |
| `pastoral` | 牧区 | 牧场 |

## 查询方法

```bash
grep -n "rural" references/state-ids.md
```

需要修改省份类型时查此文件。
