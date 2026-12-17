# HOI4 On_Actions 钩子速查表

> 按原版 00_on_actions.txt 及 DLC 文件整理。格式：**钩子名 = 什么时候触发 = ROOT/FROM 作用域 = 怎么用**

---

## 一、通用时间钩子

| 钩子名 | 什么时候触发 | 作用域 | 怎么用 |
|---|---|---|---|
| `on_startup` | 游戏加载完成时执行一次（全局，非国家 scope） | 无 ROOT，全局 | 初始化运河、大坝、数组、阵营国家列表等全局数据。**不要在这里写 every_country 太重的逻辑** |
| `on_daily` | 每个国家每天执行一次 | ROOT = 当前国家 | 每日结算、刷政治点、检查每日条件 |
| `on_daily_TAG` | 指定 TAG 的国家每天执行一次（TAG 替换为实际国家代码，如 on_daily_GER） | ROOT = 该 TAG 国家 | 只给特定国家做每日逻辑，不用在 effect 里再加 limit |
| `on_weekly` | 每个国家每周执行一次 | ROOT = 当前国家 | 每周经济结算、周常任务 |
| `on_weekly_TAG` | 指定 TAG 国家每周执行一次 | ROOT = 该 TAG | 特定国家周更逻辑 |
| `on_monthly` | 每个国家每月执行一次 | ROOT = 当前国家 | 月度结算、民族精神刷新。**要限定某国必须在 effect 里写 `if = { limit = { tag = XXX } ... }`** |
| `on_monthly_TAG` | 指定 TAG 国家每月执行一次（如 on_monthly_YHE） | ROOT = 该 TAG | 特定国家月度逻辑，自动只跑这个国家，不用加 tag limit |

---

## 二、政治类

| 钩子名 | 什么时候触发 | 作用域 | 怎么用 |
|---|---|---|---|
| `on_coup_succeeded` | 政变成功时 | ROOT = 新政府国 | 政变后加民族精神、改政体 |
| `on_government_change` | 政府变更（投降/被解放等） | ROOT = 新政府国 | 政府更换后清理旧国策、加新民族精神 |
| `on_ruling_party_change` | 执政党变更 | ROOT = 该国 | 切政党后换民族精神、改国策 |
| `on_ruling_party_change_immediate` | 同上但立即（已弃用，别用） | — | 用上面那个 |
| `on_new_term_election` | 大选结束 | ROOT = 该国 | 美国大选类随机事件 |

---

## 三、外交与战争

| 钩子名 | 什么时候触发 | 作用域 | 怎么用 |
|---|---|---|---|
| `on_send_volunteers` | 派遣远征军时 | ROOT = 派遣国 | 发志愿兵后加事件 |
| `on_recall_volunteers` | 召回远征军时 | ROOT = 派遣国 | — |
| `on_border_war_lost` | 边境战争输了 | ROOT = 输的一方 | 边境战争失败惩罚 |
| `on_war_relation_added` | 两国进入战争关系（含阵营被动参战） | ROOT = 攻击方，FROM = 防守方 | 比 on_declare_war 范围大，被动参战也触发 |
| `on_declare_war` | 正式宣战 | ROOT = 宣战国，FROM = 被宣战国 | 宣战时撤 NAP、加战时民族精神、发事件 |
| `on_war` | 国家首次进入战争 | ROOT = 参战国 | 参战后只触发一次，加战争经济 buff |
| `on_peace` | 国家退出所有战争 | ROOT = 参战国 | 和平时清除战时民族精神 |
| `on_capitulation` | 国家投降 | ROOT = 投降国，FROM = 胜利国 | 投降后加投降民族精神、傀儡化 |
| `on_capitulation_immediate` | 投降瞬间（比上面早，无延迟） | ROOT = 投降国，FROM = 胜利国 | 需要立即改状态时用 |
| `on_uncapitulation` | 国家被解放（未投降状态恢复） | ROOT = 该国 | — |
| `on_annex` | 国家被吞并 | ROOT = 吞并者，FROM = 被吞并者 | 吞战后清理、加资源 |
| `on_civil_war_end_before_annexation` | 内战结束（吞并前） | ROOT = 胜者，FROM = 败者 | — |
| `on_civil_war_end` | 内战结束 | ROOT = 胜者，FROM = 被吞并的败者 | 内战结束后加民族精神 |
| `on_puppet` | 成为傀儡国时 | ROOT = 宗主国，FROM = 傀儡 | 傀儡化后改自治等级 |
| `on_force_government` | 被强制建立政府 | — | — |
| `on_liberate` | 被解放 | ROOT = 解放者，FROM = 新独立国 | 解放后加独立民族精神 |
| `on_release_as_free` | 释放为自由国 | — | — |
| `on_release_as_puppet` | 释放为傀儡国 | — | — |
| `on_nuke_drop` | 投下核弹时 | ROOT = 投弹国 | 核爆后加事件、减稳定度 |
| `on_naval_invasion` | 开始登陆作战 | ROOT = 攻击方，FROM = 目标州 | 登陆开始时触发事件 |
| `on_paradrop` | 开始空降 | ROOT = 空降方，FROM = 目标州 | 空降时触发 |
| `on_units_paradropped_in_state` | 一个州里有空降师落地（按州算，不是按师算） | — | — |
| `on_pride_of_the_fleet_sunk` | 舰队旗舰被击沉 | — | — |

---

## 四、阵营

| 钩子名 | 什么时候触发 | 作用域 | 怎么用 |
|---|---|---|---|
| `on_create_faction` | 创建阵营时 | ROOT = 创建者，FROM = 加入者 | 建阵营后加事件 |
| `on_faction_formed` | 新阵营成立时 | — | — |
| `on_offer_join_faction` | 被邀请加入阵营时 | ROOT = 邀请者，FROM = 被邀请国 | 邀请时弹窗 |
| `on_join_faction` | 加入阵营时（**注意：add_to_faction 效果不触发这个！要用 on_offer_join_faction**） | ROOT = 加入者，FROM = 阵营领袖 | 入阵营后加 buff |
| `on_assume_faction_leadership` | 接任阵营领袖 | — | — |
| `on_leave_faction` | 退出阵营 | ROOT = 退阵营者，FROM = 阵营领袖 | 退阵营减关系 |

---

## 五、自治/傀儡

| 钩子名 | 什么时候触发 | 作用域 | 怎么用 |
|---|---|---|---|
| `on_subject_annexed` | 傀儡被宗主吞并 | — | — |
| `on_subject_free` | 傀儡被释放独立 | — | — |
| `on_subject_autonomy_level_change` | 自治等级变化 | — | 自治升降后加 buff |

---

## 六、流亡政府

| 钩子名 | 什么时候触发 | 作用域 |
|---|---|---|
| `on_government_exiled` | 政府流亡 | ROOT = 流亡国 |
| `on_host_changed_from_capitulation` | 流亡政府换宗主 | — |
| `on_exile_government_reinstated` | 流亡政府回国 | — |

---

## 七、州与国策目标

| 钩子名 | 什么时候触发 | 作用域 | 怎么用 |
|---|---|---|---|
| `on_state_control_changed` | 州控制权变更 | ROOT = 新控制者，FROM = 旧控制者，FROM.FROM = 州 ID | **注意 FROM.FROM 是州，要用要先切回国家 scope** |
| `on_justifying_wargoal_pulse` | 正当化战争目标时脉冲 | ROOT = 正当化者，FROM = 目标国 | 用来做 MTTH 类随机事件 |
| `on_wargoal_expire` | 战争目标过期 | — | — |

---

## 八、将领/元帅

| 钩子名 | 什么时候触发 | 作用域 |
|---|---|---|
| `on_unit_leader_created` | 新将领生成 | ROOT = 将领 |
| `on_army_leader_daily` | 将领每日触发 | ROOT = 将领，FROM = 将领所属国 |
| `on_army_leader_won_combat` | 将领打赢仗 | ROOT = 将领，FROM = 所属国 |
| `on_army_leader_lost_combat` | 将领打输仗 | ROOT = 将领，FROM = 所属国 |
| `on_unit_leader_level_up` | 将领升级 | — |
| `on_army_leader_promoted` | 将领晋升为元帅 | ROOT = 元帅 |
| `on_deployed_leader_defeated` | 部署的将领战败被俘 | — |
| `on_unit_leader_promote_from_ranks_veteran` | 老兵从行伍提拔 | ROOT = 将领，FROM = 单位 |
| `on_unit_leader_promote_from_ranks_green` | 新兵从行伍提拔 | ROOT = 将领，FROM = 单位 |

---

## 九、王牌飞行员

| 钩子名 | 什么时候触发 | 作用域 |
|---|---|---|
| `on_ace_promoted` | 王牌飞行员诞生 | ROOT = 国家，FROM = 王牌 |
| `on_ace_killed` | 王牌阵亡 | ROOT = 国家，FROM = 王牌 |
| `on_ace_killed_on_accident` | 王牌事故死亡 | ROOT = 国家，FROM = 王牌 |
| `on_non_ace_killed_other_ace` | 非王牌击杀王牌 | ROOT = 国家，FROM = 敌方王牌 |
| `on_ace_killed_by_ace` | 王牌被王牌击杀 | ROOT = 击杀者国，PREV = 敌方王牌，FROM = 击杀者王牌 |
| `on_ace_killed_other_ace` | 王牌击杀另一王牌 | ROOT = 击杀者国，PREV = 敌方王牌，FROM = 击杀者王牌 |
| `on_aces_killed_each_other` | 两个王牌互击同归于尽 | 触发两次，各算一次 |

---

## 十、谍报（La Resistance）

| 钩子名 | 什么时候触发 |
|---|---|
| `on_operation_completed` | 谍报行动完成 |
| `on_operative_detected_during_operation` | 特工在行动中被发现 |
| `on_operative_on_mission_spotted` | 执行任务时暴露 |
| `on_operative_captured` | 特工被捕 |
| `on_operative_created` | 新特工生成 |
| `on_operative_death` | 特工死亡 |
| `on_operative_recruited` | 特工招募成功 |
| `on_fully_decrypted_cipher` | 完全破译密码 |
| `on_activated_active_decryption_bonuses` | 激活破译加成 |

---

## 十一、军工总局 MIO

| 钩子名 | 什么时候触发 |
|---|---|
| `on_mio_size_increased` | MIO 规模扩大 |
| `on_mio_design_team_assigned_to_tech` | 设计团队分配给科技 |
| `on_mio_design_team_assigned_to_variant` | 设计团队分配给改装 |
| `on_mio_industrial_manufacturer_assigned` | 工业制造商分配 |
| `on_mio_tech_reseach_cancelled` | 取消科技研究 |
| `on_mio_tech_reseach_completed` | 科技研究完成 |
| `on_mio_industrial_manufacturer_unassigned` | 取消制造商 |

---

## 十二、和平会议

| 钩子名 | 什么时候触发 | 作用域 |
|---|---|---|
| `on_before_peace_conference_start` | 和会开始前 | ROOT = 战胜方，FROM = 战败方 |
| `on_peaceconference_started` | 和会开始 | ROOT = 战胜方，FROM = 战败方 |
| `on_peaceconference_ended` | 和会结束 | ROOT = 刚和平的国家 |

---

## 避坑要点

1. **`on_monthly` 是所有国家都跑**，要限定某国必须在 effect 里写 `if = { limit = { tag = XXX } ... }`；或者直接用 `on_monthly_XXX`（XXX 是国家 TAG），自动只给这个国家跑。
2. **`on_join_faction` 不响应 `add_to_faction` 效果**，脚本加阵营成员要用 `on_offer_join_faction`。
3. **`on_state_control_changed` 的 FROM.FROM 是州 ID**，要查国家得先切 scope。
4. **钩子会合并**：`common/on_actions/` 下所有同名钩子会叠加执行，不会互相覆盖。
5. **`on_startup` 没有国家 scope**，是全局的，要用某国 effect 必须写 `XXX = { ... }`。
6. **事件刷屏**：在 on_actions 里发 news_event 不要加 `major = yes`，否则全球广播。
7. **`use_side_message = yes` 会让所有阵营盟友看到事件**，只想让触发国自己看就改成 `no`。
