事件务必是 title = XX.t，desc = XX.d，选项则是a、b、c、f...

零、 核心作用域 (Scopes)
Definition
Supported scope:XX
Supported target:XX

ROOT = 当前触发所属的国家/实体。
FROM = 触发事件的另一个国家（如宣战目标、外交发起国）。
PREV = 上一个作用域。
FROM.FROM = 上上个作用域。
THIS = 当前块所在作用域，强制锁定当前上下文。
TAG = 指定国家作用域（如 ENG = { ... }）。
event_target: = 事件目标引用前缀（如 event_target:FRA_free）。
var: = 变量引用前缀（如 var:my_var > 5）。
token: = 标记引用前缀（用于动态存储复杂数据）。
@ROOT = 动态标记拼接符（将当前国家标签动态拼接到标记名后）。
overlord = 宗主国作用域。
capital_scope = 首都作用域。
一、 逻辑控制与条件判断
AND = { } = 逻辑与，所有子条件必须为真。
OR = { } = 逻辑或，任一子条件为真即成立。
NOT = { } = 逻辑非，反转括号内结果。
NOR = { } = 或非，所有子条件为假时成立。
NAND = { } = 与非，任一子条件为假即成立。
if = { } = 条件判断块，配合 limit 使用。
limit = { } = 条件限制块，必须嵌套在 if 或范围筛选语句内部。
else = { } = 否则执行块，紧跟在 if 块之后。
else_if = { } = 否则如果判断块，紧跟在 if 或 else_if 之后。
custom_trigger_tooltip = { } = 自定义条件提示块。custom_trigger_tooltip是custom_override_tooltip的向后兼容别名，常见于旧版mod中用来在条件块里替换显示给玩家的提示文本，使复杂的逻辑判断以更友好的本地化字符串呈现。例如在某个focus的available块里隐藏内部变量检查、只显示玩家可读的条件描述：custom_trigger_tooltip = {tooltip = my_focus_requirement_tt check_variable = { var = my_mod_progress value = 5 compare = greater_than }}。scope:any，target:none。
count_triggers = { } = 计数触发条件。count_triggers适合需要"满足若干条件中的若干个"这类模糊阈值判断的场景，例如判断某国是否同时满足"人口、工业、政治"等多项条件中的至少两项，而不要求全部成立。相比嵌套多层or/and，它让代码意图更直观、更易维护。列如：count_triggers = {amount = 2 has_war = no has_global_flag = special_event_flag threat < 0.5 is_historical_focus_on = yes}。scope:any，target:none。
random_list = { } = 随机概率列表，根据权重随机执行内部效果。random_list常用于为事件选项或决议执行后制造随机结果，例如随机赋予不同数量的政治点数、随机触发不同的国家buff，或实现概率性的剧情分支。权重数值越大，对应分支被选中的概率越高，适合制作"骰子型"随机效果。scope:any，target:none。
二、 事件与新闻系统 (Events & News)
country_event = { } = 国家事件根节点，仅满足触发条件的国家可见并交互。country_event是mod中触发剧情事件、外交对话、决策后续反应最常用的手段。典型场景包括：玩家完成国策后弹出剧情对话、AI国家自动触发势力扩张事件、以及带延迟的连锁事件链（如战争准备倒计时）。scope:COUNTRY，target:none。
news_event = { } = 新闻事件根节点，全球/阵营/目标国广播，通常无交互选项。news_event最常用于重大历史事件触发后向全球玩家广播战略动态，例如某国宣战、完成特定国策或科技突破时，让所有人通过新闻界面感知世界变化。在mod中常配合country_event使用——先用country_event处理当事国的内部逻辑，再用news_event向世界发布公告。scope:COUNTRY，target:none。
unit_leader_event = { } = 将领事件根节点，绑定特定将领。
clear_global_event_target = 暂时不知道。clear_global_event_target常用于需要在事件或决议链结束后清理临时性全局目标的场景，例如某个多步骤外交事件链完成后，释放之前通过save_global_event_target_as保存的目标国家或州，避免残留目标影响后续逻辑判断。典型场景包括清除战争调解国、外交谈判代理方等临时性全局引用。scope:any，target:none。
clear_global_event_targets = 暂时不知道。clear_global_event_targets适合在mod的"重置/清档"场景中使用，例如大型事件链结束后统一清除所有通过save_global_event_target_as保存的全局目标，防止残留引用污染后续逻辑。也常用于游戏开局初始化脚本，确保没有任何遗留的全局事件目标干扰第一次触发。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
operative_leader_event = 暂时不知道。operative_leader_event常用于情报mod中，当特工执行特定任务（如渗透、破坏、反间谍）后触发剧情事件，向玩家反馈任务结果或推进情节。例如在特工被捕或完成渗透任务时，为其宿主国家弹出对应事件，配合hours或days字段制造延迟感，模拟情报传递的真实性，列如：operative_leader_event = {id = spy_ops.5 days = 2 random_hours = 12 originator = FROM tooltip = spy_ops.5.t}。scope:CHARACTER，target:none。
id = 唯一标识符（如 GER.1）。
title = 标题本地化键，指定事件弹窗顶部显示的标题文本。
desc = 描述本地化键，指定事件弹窗主体显示的文本。
picture = 配图资源，指定事件弹窗显示的图片资源路径。
is_triggered_only = 仅限主动调用，禁用自动 trigger 扫描（yes/no）。
fire_only_once = 触发后永久标记，不重复执行（yes/no）。
hidden = 不弹窗，直接执行 immediate（yes/no）。
trigger = { } = 自动轮询检测条件块。
immediate = { } = 事件触发瞬间生效的后台效果块。
option = { } = 事件选项块。
name = 选项本地化键。
ai_chance = { } = AI选择选项的权重块（含 base 和 modifier）。
hidden_effect = { } = 隐藏效果块。hidden_effect常用于在事件或决策触发时悄悄修改游戏状态，而不让玩家在tooltip中看到"幕后操作"，例如设置追踪用的全局变量、标记任务完成状态或给AI国家静默执行补偿逻辑。典型场景是在玩家触发某个事件选项时，同时在后台记录数据或调整AI行为，保持界面干净不暴露实现细节，列如：option = {name = my_event.1.a add_political_power = 50 # 玩家可见 hidden_effect = {set_global_flag = my_mod_event_1_taken # 玩家不可见 set_variable = { my_mod_tracker = 1 }}}。scope:any，target:none。
hidden_trigger = { } = 隐藏触发条件，生效但不在UI提示中显示。hidden_trigger常用于需要临时变量计算或随机逻辑但不希望玩家在tooltip中看到中间过程的场景，例如在focus/decision的available块中先用临时变量汇总联盟成员军力、再做比较。选择正确的tooltip_evaluation模式可以避免因副作用导致的tooltip与实际结果不一致，列如：available = {hidden_trigger = {tooltip_evaluation = eval set_temp_variable = { total_members = 0 }all_allied_country = {add_to_temp_variable = { total_members = 1 }}check_variable = { total_members > 3 }}is_faction_leader = yes}。常见坑：1.忘记指定tooltip_evaluation：省略该字段会退回legacy行为，官方文档明确说明这"very likely a bug"——随机或有副作用的逻辑会产生不可预期的tooltip，新手往往误以为是其他地方的脚本错误，2.把普通无副作用条件也放进hidden_trigger：这会让玩家完全看不到该条件的满足状态，降低可读性与可调试性；hidden_trigger应只用于确实需要隐藏中间过程的逻辑，普通条件直接写在外层即可。scope:STATE, COUNTRY, CHARACTER, COMBATANT, ACE, STRATEGIC_REGION, OPERATION, INDUSTRIAL_ORG, PURCHASE_CONTRACT, RAID_INSTANCE, SPECIAL_PROJECT, FACTION，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
custom_effect_tooltip = 自定义提示文本，仅显示本地化文本不执行代码。custom_effect_tooltip常用于hidden_effect内部执行了多个实际操作，但需要向玩家展示一段自定义的、更易读的说明文本时；也常用于meta_effect或条件分支中，当实际改动的描述不够直观，需要补充额外上下文提示。例如在一个国策完成后静默修改变量，同时给出友好提示：hidden_effect = {set_variable = { var = my_mod_score value = 10 }}custom_effect_tooltip = MY_MOD_SCORE_CHANGED_TT。常见坑：1.本地化键不存在时不会报错而是显示乱码：如果填写的loc key在.yml 文件中没有对应条目，游戏不会崩溃，但界面会直接显示原始键名，新手容易误以为脚本写错而反复排查effect本身，实际问题在本地化文件缺失或语言目录不对，2.误把它当成"隐藏tooltip"的方式：custom_effect_tooltip是追加提示，不会替换或压制同块内其他effect自动生成的tooltip；若想隐藏自动tooltip，必须配合hidden_effect把实际逻辑包裹起来，单独使用custom_effect_tooltip并不能达到"只显示我的文字"的效果。scope:any，target:none。
effect_tooltip = 效果工具提示。effect_tooltip用于在不真正执行效果的情况下，将某段效果的提示文本展示给玩家，常见于需要向玩家预告某个选项将来可能触发的结果、或者在hidden_effect外层补充说明文字。例如，在事件选项中，你已经把真正的效果写在hidden_effect里，但仍希望玩家在选项界面看到完整的说明，就可以用它来"假装"展示那段效果的tooltip。列如：option = {name = my_event.1.a hidden_effect = {# 真正执行的复杂逻辑放这里，不会直接显示给玩家add_victory_points = { province = 3 value = 5 }}# 只展示 tooltip，不重复执行效果effect_tooltip = {add_victory_points = { province = 3 value = 5 }}}。常见坑：1.误以为它会真正执行效果：effect_tooltip只渲染tooltip文字，不会对游戏状态产生任何实际改变。新手常在hidden_effect外同时写了effect_tooltip又漏掉hidden_effect，导致效果根本没有执行，只是看起来"好像发生了"，2.与custom_effect_tooltip混用导致重复描述：若已经用custom_effect_tooltip写了自定义说明，再套一层effect_tooltip展示同样的内容，玩家会在UI中看到重复的两段tooltip，需要仔细规划哪种方式负责最终展示。scope:any，target:any。
show_ideas_tooltip = 强制在UI显示某民族精神的图标和修正。show_ideas_tooltip常用于国策或决议的option块中，在玩家即将获得某个idea之前，以工具提示的形式预先展示该idea的具体效果，帮助玩家做出决策。典型场景是在政治事件或国策完成时，让玩家在选项界面就能看清将要获得的idea内容，而不必另行查阅，列如：option = {name = my_event.1.a show_ideas_tooltip = my_special_idea add_ideas = my_special_idea}。常见坑：1.误把它当实际执行命令：show_ideas_tooltip只负责在界面上展示idea的描述，不会真正添加或激活任何idea；新手常以为写了它就已经"给出"了idea，忘记同时写add_ideas，导致玩家看到提示却什么也没得到，2.作用域写错：该命令只在COUNTRY scope下有效，若放在state scope的脚本块（如 every_owned_state 内部）中调用，游戏会报作用域错误或静默失效，需确保执行块处于国家作用域。scope:COUNTRY，target:none。
custom_override_tooltip = 执行内部效果但用自定义tooltip完全覆盖所有子效果的提示。custom_override_tooltip适合在复杂效果块中将多个零散的游戏状态改动（如变量操作、标志设置、单位生成）合并为一条玩家可读的提示，避免界面被大量内部细节塞满。常见场景包括：隐藏幕后数学计算的具体步骤、用一句本地化文本概括一整段触发后的连锁效果。列如：custom_override_tooltip = {tooltip = FOCUS_REWARD_INDUSTRY_TOOLTIP set_variable = { var = industrial_output value = 10 }add_to_variable = { var = global_prestige value = 5 }set_global_flag = industry_modernized}。常见坑：1.忘记tooltip字段：custom_override_tooltip块中若省略tooltip = ...，整个块内所有效果在UI中将彻底无提示显示，玩家看不到任何反馈，且游戏不一定报错，极难排查。2.误以为它能控制trigger侧的提示：custom_override_tooltip仅压制effect块内部的tooltip；若想在trigger/condition侧实现类似效果，应改用[custom_override_tooltip](/wiki/trigger/custom_override_tooltip)，混用会导致提示行为不符合预期。scope:any，target:none。
character_list_tooltip = 在UI提示框中显示满足limit条件的每个角色（或指定数量的随机角色）。character_list_tooltip常用于决策或事件选项中，向玩家展示当前满足特定条件的角色列表，例如列出所有拥有某特定trait的将领或顾问，以便玩家在选择前做出判断。配合random_select_amount可以在弹窗中只展示随机数量的角色，适合制作"随机招募"类决策的预览提示。列如：activate_targeted_decision = {target = ROOT decision = my_recruit_decision custom_effect_tooltip = my_recruit_decision_tt}character_list_tooltip = {limit = {has_trait = skilled_staffer}random_select_amount = 3}。常见坑：1.把它用在非COUNTRY scope下：该effect仅在COUNTRY scope生效，若误放在STATE或UNIT_LEADER scope中不会报错但会静默失效，检查时极难发现，2.误以为它会真正执行操作：character_list_tooltip只生成tooltip文本显示，不会对列出的角色产生任何实际效果；新手常误以为它能同时触发角色相关的逻辑，应配合every_character等effect另行处理实际操作。scope:COUNTRY，target:none。
event_option_tooltip = 在其他提示框中显示事件选项的提示文本（ROOT和FROM作用域会互换）。event_option_tooltip常用于自定义国策、决策或事件的custom_effect_tooltip场景中，当你希望在某个触发器或效果说明里直接复用已有事件选项的描述文本，而无需重复撰写本地化字符串。例如在一个国策完成效果里，向玩家预告后续事件将出现的某个选项内容：focus = {id = my_focus ... completion_reward = {custom_effect_tooltip = my_tooltip_key event_option_tooltip = my_mod_event.5.a}}。常见坑：1.选项路径写错大小写或拼写：事件选项 ID（如 my_mod_event.5.a）必须与事件文件中 id 字段完全一致，任何拼写偏差都会导致 tooltip 静默失败，既不报错也不显示文本，极难排查，2.误以为它会真正触发事件或选项效果：event_option_tooltip 仅用于显示该选项的 tooltip 文本，不会执行选项内的任何 effect，新手常将其与实际触发事件的指令混淆，导致逻辑缺失。scope:any，target:none。
show_mio_tooltip = 显示输入参数的军工组织（MIO）名称及其初始特质名称（若有）。
show_unit_leaders_tooltip = 在UI提示框中显示将领的名称。show_unit_leaders_tooltip常用于自定义事件或决策的tooltip展示中，当玩家需要直观了解某国当前指挥官列表时触发，例如在一个"检阅部队"类型的决策option里调用它来显示该国所有单位领袖的名字。它本质上是一个纯展示性effect，不改变任何游戏状态，仅用于UI信息反馈，列如：country_event = {id = my_mod.1 title = my_mod.1.t desc = my_mod.1.d option = {name = my_mod.1.a #向玩家展示本国的单位领袖名单 show_unit_leaders_tooltip = yes}}。常见坑：1.误当功能性 effect 使用：新手容易以为该 effect 会"召唤"或"创建"领袖，实际上它仅渲染 tooltip 文字，不会对任何游戏数据产生修改，若放在 hidden_effect 中调用则完全没有意义，因为隐藏块里的 tooltip 展示根本不会显示给玩家，2.Scope 混用：该 effect 只能在 COUNTRY scope 下调用，若在 STATE 或 CHARACTER scope 内使用会导致脚本报错或静默失效，需要确保执行块处于正确的国家 scope 中。scope:COUNTRY，target:none。
unlock_decision_tooltip = 显示提示文本，说明某决议将被解锁及其效果。
unlock_military_industrial_organization_tooltip = 显示提示文本，说明某军工组织（MIO）已可用（解锁）。
unlock_mio_policy_tooltip = 显示提示文本，说明某MIO政策已可用（解锁）。
unlock_mio_trait_tooltip = 显示提示文本，说明某MIO特质已可用（解锁）。
mean_time_to_happen = { } = 平均触发时间块（含 days 和 modifier）。
random_days = 随机延迟天数。
use_side_message = 使用侧边栏简短消息提示（yes）。
save_event_target_as = 保存事件目标至全局。save_event_target_as常用于在事件链或决议执行中，将某个当前作用域（如一个国家或状态）暂存为命名目标，以便后续脚本通过event_target:xxx跨作用域引用它。典型场景包括：在一个国家触发事件时保存"发起国"，然后在另一国的事件option中对其执行效果，或在复杂的for_each_scope_loop中记录某个关键迭代对象供后续逻辑复用。列如：#在某国事件的immediate块中，将自身保存为事件目标，immediate = {save_event_target_as = initiating_country} # 随后在 option 中切换作用域后仍可引用option = {name = MY_EVENT_OPTION_A every_country = {limit = { is_ally_with = event_target:initiating_country }add_political_power = 50}}。scope:any，target:none。
clear_event_target = 清除已保存的事件目标。
has_event_target = 检查事件目标是否存在。has_event_target常用于事件链或决策脚本中，在触发后续逻辑前先确认某个通过save_event_target_as保存的目标确实存在，避免脚本在目标为空时崩溃或产生意外行为。例如在一个外交事件链中，保存了谈判对象国后，后续选项需要验证该目标仍有效。scope:any，target:any。
major = 是否为重大新闻，yes则全服主要国家弹窗（yes/no）。
show_major = { } = 条件显示给主要国家。
fire_for_sender = 是否为发送国触发新闻。
generator = { } = 战争目标省份生成器。
三、 决议与任务系统 (Decisions & Missions)
civilian_factory_use = 决议需要暂时使用的民用工厂数量
unlock_decision_category_tooltip = 解锁的决议代码（仅仅是提示一下解锁什么决议）。unlock_decision_category_tooltip主要用在国策或决策的complete_effect/option块中，当你想在执行逻辑的同时向玩家显示即将解锁某个决策类别的提示文本，而不是静默地解锁。例如在某科技树国策完成后，向玩家明确展示"某外交行动类别将被解锁"的本地化名称与说明：complete_effect = {# 实际解锁逻辑由其他 effect 完成 # 此处仅显示解锁提示 tooltipunlock_decision_category_tooltip = {decision_category = my_mod_diplomacy_category}add_political_power = 50}。scope:COUNTRY，target:none。
决议类别ID = { } = 决议分类外壳。
icon = 类别/决议图标。
picture = 类别背景图。
priority = 排序优先级。
allowed = { } = 决议允许条件（决定是否显示，可为灰）。
visible = { } = 决议可见条件（决定是否完全隐藏）。
available = { } = 决议可用条件（决定是否可点击高亮）。
cost = 基础政治点数(PP)花费。
days_remove = 移除倒计时天数。
add_days_remove = 决议有效天数。add_days_remove常用于动态调整某个决议的剩余有效期，例如当玩家触发特定事件或完成特定条件时，奖励延长或惩罚缩短某项政策决议的持续时间。典型场景是"科技加速"类决议：完成国策后奖励额外30天，或触发危机事件后削减剩余天数以示代价。列如：complete_national_focus = some_focus add_days_remove = {decision = my_wartime_economy_decision days = 30 }# 事件惩罚：缩短决议剩余时间 add_days_remove = {decision = my_wartime_economy_decision days = -15}。常见坑：1.填写不存在或已过期的决议 key：decision = 后必须填写当前已被激活（玩家已选择）的决议 token，若该决议未激活，效果会静默失败且不报错，导致难以调试；务必配合 [has_decision](/wiki/trigger/has_decision) 做前置检查，2.混淆正负值方向：days 为正值是"延长"，为负值才是"缩短"剩余时间，初学者容易想当然地用正值去"提前结束"决议，实际上结果恰好相反，导致决议比预期活得更久。scope:COUNTRY，target:none。
days_re_enable = 冷却天数。
complete_effect = { } = 点击执行效果块。
remove_effect = { } = 倒计时结束移除效果块。
modifier = { } = 决议持续修正块。
cancel_trigger = { } = 提前取消条件。
cancel_if_not_visible = 不可见时自动取消。
target_array = 目标数组指定（如 ROOT.subjects）。
target_root_trigger = { } = 目标根触发条件。
target_trigger = { } = 目标触发条件块。
targets = { } = 硬编码目标列表。
targets_dynamic = 动态标识（yes/no）。
state_target = 决议省份目标指定。
on_map_mode = 地图显示模式（如 map_only）。
highlight_states = { } = 高亮省份块。
highlight_state_targets = { } = 高亮省份列表。
custom_cost_trigger = { } = 自定义非PP花费条件。
custom_cost_text = 自定义花费提示文本。
ai_will_do = { } = AI执行权重块。
dynamic_name = 动态决议名称。
activate_decision = 激活决议。activate_decision常用于在国策、事件或任务完成后，自动为玩家或AI解锁某个决议，使其出现在决议界面供点击执行。例如在一条专属科技路线mod中，完成特定国策后立即激活一个限时外交决议：completion_reward = {activate_decision = GER_demand_rhineland}。常见坑：1.Scope 错误：此effect只能在COUNTRY scope下使用，若写在STATE或CHARACTER scope内将报错或静默失效，务必确认执行块的作用域是国家，2.决议未定义或条件未满足：被激活的决议本身若存在allowed或visible限制块，activate_decision并不会绕过这些检查——决议激活后依然可能因条件不满足而不显示，需提前确保相关条件成立。scope:COUNTRY，target:none。
remove_decision = 移除决议。remove_decision常用于mod中需要手动清除某个进行中决议的场景，例如某个事件触发后强制取消玩家或AI正在激活的限时决议，或在国家转型（政变、内战结束）时清理旧阵营遗留的决议。值得注意的是，它不会触发决议的remove_effect，也不会产生冷却时间，适合"静默撤销"的需求。列如事件中：immediate = {remove_decision = diplomatic_mediation_decision}。常见坑：1.误以为会触发remove_effect：remove_decision属于"强制移除"而非正常到期，决议内定义的remove_effect块不会执行，如果该块里有重要的收尾逻辑（如清除modifier、归还资源），必须在调用remove_decision的同一上下文中手动补写这些效果，2.在非COUNTRY scope下使用：该effect仅支持COUNTRY scope，若写在every_owned_state或角色相关的scope内会导致脚本解析错误，需确保执行块归属于正确的国家。scope。scope:COUNTRY，target:none。
remove_decision_on_cooldown = 暂时不知道。当玩家通过某个决策触发冷却计时后，若剧本逻辑需要提前重置该决策（例如完成特定国策、签署协议或满足特殊条件时），可用此effect强制移除冷却状态，让玩家立刻再次激活该决策。常见于需要动态调整决策可用性的事件链mod，例如"外交谈判"类决策在达成特定条件后允许立即重新使用，列如：remove_decision_on_cooldown = my_diplomatic_negotiation_decision。常见坑：仅对处于冷却中的决策有效：若该决策当前并不在冷却状态（例如从未触发过，或已被其他方式移除），此effect不会产生任何效果，不要误用它来"激活"一个普通决策——那是activate_decision的职责。scope:COUNTRY，target:none。
set_decision_category_visible = { } = 设置决议类别可见。
activate_mission = 激活任务。activate_mission常用于通过事件或国策完成后绕过任务自身的触发条件，强制激活某个限时任务（mission），适合那些需要在特定剧情节点推进任务链而又无法保证触发条件满足的场景。例如：completion_reward = {activate_mission = GER_ultimatum_mission}。scope:COUNTRY，target:none。
activate_mission_tooltip = 暂时不知道。activate_mission_tooltip常用于焦点树或决策的option块中，当你需要向玩家预告某个任务即将被激活但实际激活逻辑由其他条件或effect单独处理时，用它来生成更友好的提示文本。例如在一个国家专属焦点完成后，先以tooltip告知玩家"此任务将启动"，再由后续触发器实际调用activate_mission：complete_national_focus = SOV_prepare_offensive focus_effect = {activate_mission_tooltip = SOV_winter_offensive_mission # 实际激活由事件或条件延迟触发 country_event = { id = sov.42 days = 3 }}。scope:COUNTRY，target:none。
remove_mission = 移除任务。remove_mission常用于需要手动中止某个限时任务的场景，例如玩家做出某个选择后任务分支切换、或剧情事件触发时需要清除旧的任务而不触发其超时惩罚或完成奖励。典型场景是当一个互斥任务组中玩家选择了路线A，需要静默移除路线B对应的激活任务。列如：option = {name = my_event.1.a remove_mission = GER_military_intervention_mission activate_mission = GER_diplomatic_solution_mission}。常见坑：1.误以为会执行超时或完成逻辑：新手常将remove_mission与任务自然到期混淆，实际上该命令会跳过所有complete_effect和timeout_effect块，若希望结算奖励应先手动调用相关effect再执行移除，2.在任务未激活时直接调用：对一个当前未激活的任务执行 remove_mission 不会产生实际效果，但可能在游戏日志中留下警告，建议配合 [has_active_mission](/wiki/trigger/has_active_mission) 做保护性判断。scope:COUNTRY，target:none。
has_active_mission = 检查任务激活状态。has_active_mission常用于任务链设计中，当某个任务激活后需要锁定其他选项、显示特定提示或触发后续事件时作为前置条件判断。例如在available或trigger块里检测玩家是否已处于某个倒计时任务的进行中，以防止重复触发或提供互斥逻辑，列如：在另一个决策的available里避免与正在进行的任务冲突 available = {NOT = { has_active_mission = my_expansion_mission }}。常见坑：1.任务ID拼写与missions文件不一致：has_active_mission的值必须与missions文件夹中对应任务块的键名完全一致（区分大小写），写错ID不会报错但永远返回假，导致逻辑静默失效，排查时极难发现，2.误以为任务完成后仍为"active"：任务超时或被完成后即不再处于激活状态，该trigger会立刻返回假；若需要检测"曾经触发过"的状态，应改用[has_country_flag](/wiki/trigger/has_country_flag) 配合在任务complete_effect中设置标记旗帜来持久记录。scope:COUNTRY，target:none。
add_days_mission_timeout = { } = 修改任务超时天数。当玩家在完成某个国策或事件后需要为进行中的任务争取更多执行窗口时，可用此effect动态延长任务的倒计时。例如在一个"战时紧急法案"事件中，允许玩家消耗政治点换取任务宽限期：option = {name = war_emergency.1.a add_political_power = -50 add_days_mission_timeout = {mission = my_critical_war_mission days = 30}}。常见坑：在任务已超时或未被激活的情况下调用此effect不会产生任何效果，因此建议在执行前用[has_active_mission](/wiki/trigger/has_active_mission) 进行保护性判断，否则整个逻辑链会在没有任何提示的情况下中断。scope:COUNTRY，target:none。
days_mission_timeout = 定义任务超时天数。
is_good = 任务正负反馈标识（no超时负面，yes超时正面）。
activation = { } = 任务激活条件。
timeout_effect = { } = 超时效果块。
cancel_effect = { } = 取消效果块。
selectable_mission = 任务可手动取消标识。
四、 国策树系统 (National Focus)
focus = { } = 国策节点定义。
shared_focus = { } = 共享国策定义。
shared_focus = 调用共享国策。
prerequisite = { } = 国策前置条件（含 focus）。
mutually_exclusive = { } = 国策互斥条件。
relative_position_id = 国策相对UI位置。
initial_show_position = { } = 国策树初始展开位置。
continuous_focus_position = { } = 持续国策UI坐标。
bypass = { } = 国策绕过条件（满足则自动完成）。
completion_reward = { } = 国策完成奖励。
select_effect = { } = 国策选择（开始研究）效果。
complete_tooltip = { } = 强制在UI显示特定完成提示。
cancel_if_invalid = 无效时取消。
available_if_capitulated = 投降时可用。
complete_national_focus = 强制完成国策。
uncomplete_national_focus = { } = 撤销/取消国策。
unlock_national_focus = 解锁国策。
has_completed_focus = 检查国策完成状态。
focus_progress = { } = 检查国策进度。
mark_focus_tree_layout_dirty = 刷新国策树UI布局。
五、 变量、数组与数学运算
set_variable = { } = 设置变量（含var, value）。set_variable常用于追踪动态数值状态，例如记录玩家积累的资源点数、阶段进度或自定义计数器。与其他算术effect配合，可构建完整的"变量经济系统"，如每次触发事件时先set_variable初始化基准值，再叠加修正量。列如：初始化一场内战的伤亡计数器 country_event = {id = my_mod.1 immediate = {set_variable = {var = civil_war_casualties value = 0}}option = {name = my_mod.1.a # 后续用 add_to_variable 累加 add_to_variable = {var = civil_war_casualties value = 500}}}。常见坑：1.作用域混淆：set_variable 写入的变量归属于当前 scope（国家、州、角色等），若在国家 scope 下写入后跑到州 scope 里直接读取同名变量，会发现值不存在或读到旧值——必须通过 ROOT/FROM 等限定词明确指向正确 scope，2.覆盖而非累加：新手常把 set_variable 当 add_to_variable 使用，在循环或连续触发中每次都用 set_variable 赋固定值，导致之前的累计结果被完全覆盖清零，应区分"初始化"与"增量修改"的时机。scope:any，target:none。
add_to_variable = { } = 变量累加。add_to_variable最常用于追踪累计数值的mod场景，例如记录玩家发动战争的次数、累计征召的人口，或动态积分系统中向某个变量叠加分值。它与set_variable的区别在于它是叠加而非覆盖，因此适合多个事件都可能触发、每次只贡献一部分数值的设计。列如：每次触发事件时，给国家的"战争积分"变量加上当前军事力量值country_event = {id = my_mod.1 option = {name = my_mod.1.a add_to_variable = {var = war_score_total value = army_strength  # 引用另一个变量作为增量 }}}。常见坑：1.对未初始化变量叠加：若目标变量 var 从未被 set_variable 赋值，游戏会将其视为 0 开始叠加，表面上看似正常，但在某些版本或特定 scope 下可能导致 has_variable 检测不一致，建议始终在 on_startup 或事件触发前显式初始化变量，2.value 字段误填变量名字符串：value 接受数字字面量或同 scope 下已定义的变量名（不加引号），若误将变量名写成带引号的字符串，游戏不会报错但只会读入 0 或报解析警告，导致变量始终不增加，排查时极易忽略。scope:any，target:none。
multiply_variable = { } = 变量乘法。multiply_variable常用于动态数值缩放场景，例如根据某项加成系数对已积累的资源变量进行乘法放大，或在科研/经济mod中将基础产量乘以效率倍率。下例演示将production_output变量乘以1.5的效率系数：在某事件的option块中，将产量变量扩大为原来的1.5倍 multiply_variable = {var = production_output value = 1.5}。常见坑：1.忘记变量未初始化就直接相乘：若目标变量从未被set_variable赋值，其默认值为0，乘以任何数仍为0，不会报错但结果完全静默地出错，新手很难察觉，2.将value写成变量名字符串而非数值或var:xxx引用：value字段若要引用另一个变量应写 value = var:some_var，直接写裸字符串会导致脚本解析失败或被当作0处理。scope:any，target:none。
divide_variable = { } = 变量除法。divide_variable常用于需要对变量做归一化或平均值计算的mod场景，例如将某国积累的"总资源收益"除以回合数以得到"每回合平均值"，或将一个人口变量按比例缩放以适配UI显示范围。以下是一个计算平均工厂产出的示例：将累计产出总量除以统计周期数，得到平均产出 divide_variable = { var = total_factory_output value = num_of_weeks}。常见坑：1.除数为零未做保护：HOI4 脚本不会自动报除零错误，但结果会变成 0 或产生异常值。务必在 divide_variable 前使用 [check_variable](/wiki/trigger/check_variable)（配合 if 块）判断除数变量的值是否大于零，再执行除法，2.混淆var字段与value字段的类型：value可以填写固定数字，也可以填写另一个变量名，但若填写的变量名在当前scope下不存在，游戏会静默将其视为0，导致结果异常，新手容易误以为是逻辑错误而长时间排查。scope:any，target:none。
clamp_variable = { } = 限制变量范围。clamp_variable常用于需要对动态变量做边界保护的场景，例如经济系统中的资源值、自定义势力好感度或人口数量，防止其因连续加减操作而超出合理范围（如负值或溢出上限）。典型场景是玩家触发事件后对某变量做修正，紧接着立刻夹断以保证其合法性。列如：每月脉冲：对玩家的"民心值"进行加减后，将其约束在 0~100 之间 add_to_variable = { var = popular_support value = stability_bonus }clamp_variable = {var = popular_support min = 0 max = 100}。常见坑：1.min大于 max 时结果反直觉：官方说明执行顺序是 Max( Min(var, max), min )，若 min > max，最终结果将始终等于 min 而非预期中间值，且只在 debug 模式下才会输出错误日志，Release 版本下会静默产生错误行为，务必确保 min ≤ max。2.误用字面量代替变量名：min/max 既可以是数字字面量也可以是变量名，但变量名必须是当前 scope 下已存在且有值的变量；若引用了一个尚未初始化（不存在）的变量作为边界，该边界将被当作 0 处理，导致夹断行为与预期完全不符，且不会有明显报错提示。scope:any，target:none。
check_variable = { } = 变量检查判断。check_variable最常见于追踪玩家自定义计数器、资源变量或阶段进度的场景，例如判断某个事件链已触发次数是否达到阈值，或验证通过set_variable累积的"声望点数"是否足以解锁某决议。下面示例判断一个国家的"势力值"变量是否大于等于 50，才允许触发某决议：available = {check_variable = {var = my_mod_influence_points value = 50 compare = greater_than_or_equals}}。常见坑：1.变量未初始化就直接比较：若目标变量从未被set_variable或add_to_variable赋过值，check_variable读取结果为0，但在某些上下文中会静默失败或产生非预期结果，务必在初始化事件或on_startup中提前赋默认值，并搭配has_variable做保护判断，2.比较符写成等号赋值语法：新手习惯把 compare = equals与effect块的赋值混淆，或在简写形式中误用 = 表示"相等比较"（实际简写相等应写 { varname = 0 }），导致逻辑语义不符合预期，需注意简写形式与完整形式的等价关系。scope:any，target:any。
set_temp_variable = { } = 临时变量设置。set_temp_variable常用于需要在单次事件或effect块内进行临时数值运算的场景，例如动态计算奖励兵力数量、根据国家当前状态临时存储中间值再传入循环。由于temp variable仅在当前effect块的生命周期内存在，它天然适合"用完即弃"的计算过程，不会污染全局变量空间。列如：在事件中临时计算要给予的补给量 option = {name = my_event.1.a set_temp_variable = { var = bonus_supply value = 50 }multiply_temp_variable = { var = bonus_supply value = stability }add_to_variable = { var = national_supply value = bonus_supply }}。常见坑：1.误以为 temp variable 可以跨事件链传递：temp variable 的作用域仅限于当前执行块，事件结束后即销毁。如果需要在下一个事件或 on_action 中继续使用该值，必须改用 [set_variable](/wiki/effect/set_variable) 将其持久化到普通变量，2.直接用 temp variable 名作为 value 引用时漏写正确引用方式：将另一个变量的值赋给 temp variable 时，value 字段应填写源变量的完整引用路径（如 ROOT.some_var），而不是裸字面量，否则会被解析为数字 0 或报错。scope:any，target:none。
multiply_temp_variable = { } = 临时变量乘法。multiply_temp_variable常用于动态伤害/奖励计算场景，例如根据某个基础值乘以倍率得到最终结果，再赋予到国家或状态上。典型场景包括：按科技等级缩放生产加成、按人口比例计算征兵数量等。列如：计算最终援助物资数量 = 基础量 × 战争支持度系数 set_temp_variable = { var = aid_amount value = 500 }set_temp_variable = { var = war_support_ratio value = ROOT.war_support }divide_temp_variable = { var = war_support_ratio value = 100 }multiply_temp_variable = { var = aid_amount value = war_support_ratio }add_to_variable = { var = stored_aid value = aid_amount }。常见坑：1.忘记临时变量的生命周期：temp variable 仅在当前效果块执行期间存在，跨 event option 或跨 on_action 后就会消失，不要期望它在下一个触发点还保有乘法结果，需持久化时应改用 [set_variable](/wiki/effect/set_variable) 存到普通变量，2.直接对未初始化变量做乘法：如果目标变量此前从未被 set_temp_variable 赋值，其初始值为 0，任何数乘以 0 仍为 0，导致结果始终归零且极难排查——务必在乘法前确认变量已被赋予有效初始值。scope:any，target:none。
force_update_dynamic_modifier = 立即刷新当前scope的动态修正器，无需等待每日更新。适合变量变更后需要即时反映效果的场景。当你通过add_dynamic_modifier或remove_dynamic_modifier修改某个scope的动态修正后，游戏默认等到每日更新才重新计算实际效果；如果mod逻辑要求修正在同一事件/决议链中立即生效（例如后续触发器需要读取它的数值），就应在操作完成后立即调用此effect。典型场景是在一个事件option里先给某国家移除旧动态修正、添加新动态修正，再强制刷新，确保UI和后续脚本看到的都是最新状态。列如：option = {name = my_event.1.a remove_dynamic_modifier = { modifier = old_war_economy }add_dynamic_modifier = { modifier = new_war_economy }force_update_dynamic_modifier = yes # 立即生效，不等日更 }。常见坑：1.忘记调用导致数值滞后：在同一执行块里修改动态修正后，如果后续逻辑（如同一 hidden_effect 里的触发器判断或 UI 反馈）依赖修正结果，却没有加 force_update_dynamic_modifier = yes，会出现"改了但没生效"的假象，排查起来极为隐蔽，2.在没有动态修正变动的地方滥用：此命令会强制重新计算当前 scope 的所有动态修正，频繁在大量 scope 或每日脉冲中无条件调用会产生不必要的性能开销，应仅在确实有修正变动、且需要即时生效的时机才调用。scope:STATE, COUNTRY, CHARACTER, SPECIAL_PROJECT，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_to_array = { } = 数组添加。add_to_array常用于需要动态追踪一组国家、省份ID或数值的mod场景，例如记录"已被占领的核心州"列表或"参与同盟的所有国家 TAG"。配合循环和数组遍历，可以实现复杂的自定义逻辑，如统计满足条件的州数量并供后续效果读取。列如：将所有被敌方占领的核心州ID收集进数组，供后续处理 clear_array = { array = occupied_core_states }every_state = {limit = {is_core_of = ROOT NOT = { is_owned_by = ROOT }}add_to_array = {array = occupied_core_states value = THIS}}。常见坑：1.忘区分临时数组与持久数组：若只在事件内部临时使用，应改用 add_to_temp_array；使用 add_to_array 写入的数据会随存档持久保存，若忘记在适当时机调用 clear_array 清理，数组会跨事件不断累积旧数据导致逻辑错误，2.value 省略时写入的是当前 scope 而非数值：不带 value 字段时，add_to_array 默认将当前 scope（如当前国家或州）作为元素写入；若本意是写入一个数字变量，必须显式指定 value = <变量或数字>，否则后续用 check_variable 或数学运算读取该数组时会因类型不符而出错。scope:any，target:none。
clear_array = 数组清空。clear_array常用于需要在每次事件触发或循环迭代前重置动态数组内容的场景，例如在AI决策逻辑或动态列表构建中，先清空旧数据再重新填充，避免数组内容累积产生错误结果。典型场景是每月脉冲事件中重新统计符合条件的国家列表。列如：每次事件触发时，先清空旧的候选国家数组，再重新填充immediate = {clear_array = candidate_countries every_country = {limit = { is_major = yes }add_to_array = { array = candidate_countries value = THIS }}}。常见坑：1.误用于临时数组应改用 clear_temp_array：clear_array 操作的是持久化数组（保存在存档中），若只需要在单次事件内临时使用的数组应使用 [clear_temp_array](/wiki/effect/clear_temp_array)，否则会造成不必要的存档膨胀甚至数据污染，2.清空不存在的数组不会报错但也无效：如果数组名拼写错误或尚未初始化，游戏不会给出任何提示，后续 add_to_array 填充看似正常，却可能在其他地方引用了同名但大小写不一致的"另一个"数组，导致难以排查的逻辑错误。scope:any，target:none。
find_highest_in_array = 遍历数组找最大值，存入临时变量。value（默认'v'）存值，index（默认'i'）存下标。find_highest_in_array常用于需要从一组动态数值中找出最大值的场景，例如：在多国博弈mod中比较各国的某项资源、工厂数或分数，找出领先的国家索引后再据此触发特殊事件或奖励。典型用法是先用 add_to_array 填充一个数值数组，再用本命令扫描出最高值及其位置。列如：假设已将各国得分写入 scores_arrayfind_highest_in_array = {array = scores_array value = best_score   # 最高分存入 temp 变量 best_score index = best_index   # 最高分的下标存入 temp 变量 best_index }# 之后可用 best_score / best_index 驱动后续逻辑 if = {limit = { check_variable = { best_score > 100 } }set_variable = { winner_index = best_index }}。常见坑：1.忘记 value / index 使用的是临时变量：省略这两个字段时默认使用 v 和 i，若同一执行块内其他循环（如 for_each_loop）也在使用默认迭代变量，会互相覆盖，导致结果不可预期——务必为不同的查找操作指定唯一的变量名，2.对空数组调用本命令：若数组在执行时为空（长度为 0），value 和 index 将不会被写入任何有意义的值，后续用 check_variable 读取它们时可能得到上一次遗留的旧数据或 0，应在调用前先用 [collection_size](/wiki/trigger/collection_size) 或逻辑保护确认数组非空。scope:any，target:any。
find_lowest_in_array = 遍历数组找最小值。find_lowest_in_array常用于需要从一组数值中找出最小者的场景，例如在多国竞争系统中找出工业产值最低的国家索引，或在资源分配mod中定位存量最少的那一格。下面是一个简单示例，从resource_pool数组中找出最低值并记录其索引：find_lowest_in_array = {array = resource_pool value = min_val   # 最低数值存入 temp 变量 min_val index = min_idx   # 对应索引存入 temp 变量 min_idx} #之后即可用 min_val / min_idx 做后续判断或操作。常见坑：1.忽略默认变量名冲突：value 和 index 字段不填时默认使用 v 和 i，而这两个名字在嵌套的 for_each_loop / while_loop_effect 内同样是默认迭代变量名，混用会导致外层循环的 v/i 被本命令覆盖，产生难以排查的逻辑错误——建议始终显式指定有语义的变量名，2.对空数组调用：若数组在执行时元素数量为 0，本命令的行为未定义，结果变量可能保留上一次运行的脏值，事先用 [collection_size](/wiki/trigger/collection_size) 或 [check_variable](/wiki/trigger/check_variable) 确认数组非空是良好习惯。scope:any，target:any。
for_loop_effect = 数值循环。start/end/add/compare控制步进，value存当前迭代值，break变量非零时中断。for_loop_effect适合需要批量、规律性重复执行效果的场景，例如按固定间隔为多个省份累加变量、动态填充数组，或批量创建具有递增参数的单位。下面示例展示如何将 0、10、20、30、40 依次累加到一个变量中：for_loop_effect = {start = 0 end = 50 compare = less_than add = 10 value = current_step add_to_variable = {var = my_total value = var:current_step}}。常见坑：1.忘记break 变量的重置：break 临时变量一旦被设为非零，循环就会终止；若在同一事件的其他逻辑中该变量已被赋值且未清零，下次进入循环时会立即退出，导致循环体一次都不执行。建议在循环前用 set_temp_variable = { var = break_name value = 0 } 显式清零，2.end 与 compare 的边界混淆：默认比较方式是 less_than（严格小于），若把 end 设成与目标最后一个期望值相同，最后一次迭代实际上不会执行——需要改用 less_than_or_equals 或将 end 加一，否则末尾迭代会静默跳过，产生难以察觉的差一错误。scope:any，target:any。
add_to_temp_variable = 将数值、变量或数学表达式的结果累加到临时变量中。add_to_temp_variable常用于需要在单次事件或决议处理流程中累计计算中间值的场景，例如统计满足条件的州数量、叠加多个来源的奖励数值，而不污染持久化变量。典型用法是先用set_temp_variable初始化基础值，再多次调用本指令叠加增量，最后将结果用于判断或赋值给正式变量。列如：统计同盟国数量并存入临时变量 set_temp_variable = { var = ally_count value = 0 }every_country = {limit = { is_in_faction_with = ROOT }add_to_temp_variable = { var = ally_count value = 1 }}# 此后可用 check_variable 消费 ally_count。常见坑：1.未初始化直接累加：若在使用前没有用 set_temp_variable 赋初值，临时变量的起始值并非保证为 0，可能沿用同一帧内其他逻辑残留的值，导致计算结果不可预期，2.误把临时变量当持久变量使用：临时变量仅在当前脚本执行帧内有效，不能跨事件、跨国家 scope 读取；若需要在后续事件中继续使用计算结果，应在本次执行末尾通过 set_variable 将其持久化保存。scope:any，target:none。
clamp_temp_variable = 将临时变量的值限制在两个数值或变量之间。clamp_temp_variable常用于数值计算后的边界保护场景，例如在动态生成资源分配、人口计算或自定义游戏机制时，确保某个临时变量的值不会超出合理范围（如负数兵力、超额补给等）。计算完成后立即钳位，可避免后续逻辑因异常值产生连锁错误。列如：计算玩家可调配的"超编师团数"，限制在 0 到当前师团上限之间 set_temp_variable = { var = excess_divisions value = total_divisions }subtract_from_temp_variable = { var = excess_divisions value = division_cap }clamp_temp_variable = {var = excess_divisions min = 0 max = division_cap}。常见坑：1.min/max 顺序写反或 min > max：如果 min 的值（或变量的当前值）大于 max，结果未必报错，但会产生无法预料的钳位行为，建议在逻辑上先确保 min ≤ max，必要时用 [check_variable](/wiki/trigger/check_variable) 做前置断言，2.误将普通变量名写入 var 字段：clamp_temp_variable 只对 temp variable（临时变量）生效，若目标是跨 scope 或跨事件保留的持久变量，应改用 [clamp_variable](/wiki/effect/clamp_variable)，否则修改不会产生任何持久效果。scope:any，target:none。
clear_temp_array = 清空临时数组的所有内容。clear_temp_array常用于需要在同一事件或effect块中复用同名临时数组的场景，例如先用数组收集一批国家或州，处理完毕后清空再重新填充，避免上一轮残留数据污染结果。在循环类脚本（如统计满足条件的国家数量）中，每次进入新的判断分支前清空数组可确保数据干净。列如：先收集所有符合条件的州，处理后清空以便复用every_state = {limit = { is_controlled_by = ROOT }add_to_temp_array = { array = controlled_states val = THIS }}find_highest_in_array = { array = controlled_states out = best_state }#处理完毕，清空以便后续逻辑复用同名数组 clear_temp_array = controlled_states。常见坑：1.误用 clear_array 而非 clear_temp_array：clear_array 清除的是持久变量数组（保存在存档中），而 clear_temp_array 只作用于当前执行帧的临时数组，两者不可混用；用错会导致意外清除存档数据或脚本报错，2.以为 temp array 会自动清空：临时数组在同一事件/effect 执行链内是持续存在的，并不会在每个 effect 块开头自动重置，若同一链路多次填充同名数组而不手动清空，元素会不断叠加，造成重复计算或数组越界异常。scope:any，target:none。
clear_variable = 清除并删除指定变量。clear_variable常用于mod中变量的生命周期管理，例如在某个事件流程结束后清除不再需要的计数器或临时状态标记，避免变量残留导致后续逻辑误判。也可以在循环或递归效果结束时，将用于迭代的变量重置干净，保持脚本状态整洁。列如：#当外交谈判事件链结束时，清除用于追踪回合数的变量 country_event = {id = diplomacy.10 option = { name = diplomacy.10.a # 处理结算逻辑... clear_variable = negotiation_rounds}}。常见坑：1.清除后立即读取：新手有时在同一个 option 块中先 clear_variable，随后又在下方的触发器或效果中引用该变量（如 check_variable），此时变量已不存在会导致条件永远不满足或脚本报错，应确认清除时机在所有读取操作完成之后，2.误将 scope 写入语法：clear_variable 的值直接是变量名字符串（如 clear_variable = num_dogs），不需要也不支持写成 var:num_dogs 或带 scope 前缀的形式，照搬 set_variable 的赋值语法会导致解析失败。scope:any，target:none。
divide_temp_variable = 将临时变量除以数值、变量或数学表达式。divide_temp_variable常用于需要计算平均值、比率或按比例缩放数值的mod场景，例如将某国总工厂数除以州数来得到"每州平均工厂数"，或将某个累计伤亡数除以参战师团数来得到"平均损耗"。以下示例计算人均 IC 并存入临时变量：#先将总工业值存入 temp 变量，再除以人口基数 set_temp_variable = { var = per_capita_ic value = ROOT.industrial_capacity_factory }divide_temp_variable = {var = per_capita_ic value = ROOT.manpower if_zero = 0}。常见坑：1.除数为零未处理：若省略 if_zero 字段，除数为 0 时变量会被置为 0，但在某些版本或特定运算链里这可能静默破坏后续逻辑；务必显式写明 if_zero 的期望回退值，而非依赖默认行为，2.误用 divide_variable 替代：divide_temp_variable 操作的是本地临时变量（temp variable），只在当前事件/效果块生命周期内有效；若误用 divide_variable 去除一个本应是临时变量的目标，会意外创建或污染持久变量，造成存档污染或数值异常。scope:any，target:none。
for_each_loop = 遍历数组中的每个元素并执行子效果。for_each_loop最适合需要对同一个数组里的每个元素逐一执行操作的场景，例如遍历一个存储了多个State ID的数组并依次执行建设、给每个动态存储的国家tag添加修正器等。相比手动展开逻辑，它能让批量处理数组数据的代码保持简洁且易于维护。列如：#示例：遍历一个存储省份 VP 的数组，逐一设置胜利点数 set_temp_variable = { my_array^0 = 3 }set_temp_variable = { my_array^1 = 7 }set_temp_variable = { my_array^2 = 15 }for_each_loop = {array = my_array value = v        # 当前元素值存入 v index = i        # 当前下标存入 i # 在此对 v 执行操作，例如记录日志或做条件判断后 break if = {limit = { check_variable = { v = 7 } }set_temp_variable = { break = 1 } # 找到目标值后提前退出 }}。常见坑：1.忘记 break 变量需要手动置零：break 默认名是 break，但如果上文某处已把它设为非零值，进入循环时会立刻跳出而不执行任何效果。养成习惯在循环前用 set_temp_variable = { break = 0 } 显式重置，或改用自定义名称避免命名冲突，2.把 for_each_loop 当作 scope 切换器：循环体内的 scope 仍是进入循环时的 scope，v 和 i 只是普通临时变量（数值），不能直接把它们当作国家/省份 scope 来调用需要 scope 的命令；若要对存储的 tag 或 state ID 执行 scope 级操作，需要配合 random_scope_in_array 或 for_each_scope_loop 等专用命令。scope:any，target:any
modulo_temp_variable = 对临时变量执行取模运算。modulo_temp_variable常用于循环计数、周期性判断或将数值限定在某个范围内的场景，例如每隔N天触发一次事件、或将随机值映射到固定区间。在生成程序化内容（如地图格子编号分组、轮询国家列表索引）时也非常实用。列如：# 示例：判断当前循环计数是否是3的倍数 set_temp_variable = { var = remainder value = counter }modulo_temp_variable = { var = remainder value = 3 }if = {limit = { check_variable = { var = remainder value = 0 } } # 每3次执行一次的逻辑 add_to_variable = { var = milestone_count value = 1 }}。常见坑：1.直接对原始变量取模导致数据丢失：modulo_temp_variable 会就地修改 var 指定的变量，如果直接写入业务用的计数器变量，该变量的原始值就被余数覆盖了。应先用 set_temp_variable 把值拷贝到一个临时中间变量，再对中间变量做取模，2.除数（value）为 0 导致脚本异常：value 字段若在运行时解析为 0，会引发除零错误使效果静默失败甚至报错。在 value 来自动态变量时，务必先用 [check_variable](/wiki/trigger/check_variable) 或 [clamp_temp_variable](/wiki/effect/clamp_temp_variable) 保证其大于 0。scope:any，target:none。
modulo_variable = 对常规变量执行取模运算。modulo_variable常用于需要"循环周期"逻辑的mod场景，例如将一个不断累加的计数器限制在某个范围内（如星期/月份轮转、棋盘格编号循环），或在随机事件中对某个变量取余以分配到离散档位。下面示例将 week_counter 对 7 取余，使其始终保持在 0–6 的星期索引范围内：#每次事件触发时推进计数，然后取余保持在 [0,6] add_to_variable = { var = week_counter value = 1 }modulo_variable = {var = week_counter value = 7}。常见坑：1.除数（value）为 0 会导致脚本报错或产生未定义行为：游戏引擎不会自动跳过除以 0 的运算，务必在执行前通过 [check_variable](/wiki/trigger/check_variable) 或 [clamp_variable](/wiki/effect/clamp_variable) 确保 value 不为零，2.var 必须是已存在且已赋值的变量：如果目标变量从未被 set_variable 或 add_to_variable 初始化就直接取模，余数结果通常为 0 或不可预期，新手容易误以为脚本执行正常而忽略初始化步骤。scope:any，target:none。
random_scope_in_array = 从数组中随机选取一个元素，并将作用域切换至该元素执行效果。random_scope_in_array常用于从动态构建的国家/州列表中随机抽取一个目标执行操作，例如在事件中随机选一个盟友提供援助、或从存储的省份列表中随机挑选一个执行破坏效果。与 for_each_scope_loop 不同，它只执行一次，避免批量触发的性能压力。列如：#从预先存储的国家数组中随机取一个，向其转让一个州 random_scope_in_array = {array = candidate_countries limit = {is_in_array = { array = candidate_countries value = THIS }has_variable = ready_flag}save_event_target_as = chosen_target} # 随后在 event_target:chosen_target 作用域下使用 goto_state 等进一步操作。常见坑：1.忘记 array 中存的是 scope 还是数值：random_scope_in_array 要求数组元素必须是可切换的 scope（如国家、州），若数组里存的是普通数值（用 add_to_array = { array = x value = 3 } 压入的字面量），运行时无法切换 scope 会静默失败；存数值请改用 for_loop_effect 或 find_highest_in_array，2.limit 中误用不存在的 trigger：limit 块是 trigger 上下文，只能写 trigger 白名单中的命令；例如想判断当前 scope 是否处于战争状态，应写 has_war = yes 而非杜撰的 is_at_war = yes，后者不会报错但永远为假，导致随机池意外为空。scope:any，target:any。
randomize_temp_variable = 将临时变量设置为一个随机数值。randomize_temp_variable常用于需要引入随机性的事件结果中，例如随机化战斗损失数量、随机生成资源奖励点数或决定随机事件分支权重。相比直接写死数值，它能让mod的结果更具不可预测性，提升游玩体验。列如：#在事件选项中随机生成一个奖励政治点数（0~5 之间的均匀分布） option = {name = my_event.option_a randomize_temp_variable = {var = temp_pp_gain distribution = uniform min = 0 max = 5}round_temp_variable = temp_pp_gain add_political_power = temp_pp_gain}。常见坑：1.忘记对结果取整：uniform 分布默认产出浮点数，若直接将 temp_variable 传给只接受整数的 effect（如 add_manpower），脚本不会报错但会静默截断或产生非预期值，务必先调用 round_temp_variable，2.binomial 漏写 max / poisson 漏写 lambda：binomial 在指定 min 时 max 为必填，poisson 的 lambda 始终必填；遗漏这些字段不会有明显错误提示，但分布参数会回退到默认行为，导致随机结果完全不符合预期。scope:any，target:none。
randomize_variable = 将常规变量设置为一个随机数值（参考randomize_temp_variable）。randomize_variable的实际行为等同于randomize_temp_variable，用于对一个已声明的普通变量（非临时变量）赋予随机数值，常见于需要持久化随机结果的场景，例如给某个国家生成一次性随机事件权重或随机资源储量。与临时变量版本的区别在于，结果会保存在 scope 上供后续逻辑反复读取。列如：#为当前国家生成一个随机储量值并存入持久变量 country_event = {immediate = {set_variable = { var = resource_roll value = 0 }randomize_variable = {var = resource_roll min = 1 max = 100 }if = {limit = { check_variable = { var = resource_roll value > 80 } }add_victory_points = { province = 1234 value = 5 }}}}。常见坑：1.变量未预先声明就随机化：直接对一个从未 set_variable 过的变量调用 randomize_variable，在部分版本中会产生脚本警告甚至静默失败，务必先用 set_variable 赋初值，2.误将临时变量名传入：randomize_variable 操作的是持久变量，若变量名以 temp_ 命名约定书写但实为普通变量，逻辑上不会出错，但容易与 randomize_temp_variable 混淆，导致跨 effect 块读取时拿到的是未初始化的临时变量而非预期的持久值。scope:any，target:none。
resize_array = 调整数组的大小。resize_array常用于动态管理数组长度的mod场景，例如在事件链中维护一个"候选国家列表"或"任务队列"，需要在某一阶段截断多余元素或扩充占位槽时使用。比如在一个轮次制系统中，每轮结束后将记录数组裁减到固定大小，避免数组无限增长拖慢性能：#每轮结束后把任务队列裁剪到最多 5 个槽位 resize_array = {array = global.mission_queue size = 5} # 扩充数组到 10 个元素，新元素默认填 0resize_array = {array = global.slot_pool size = 10 value = 0}。常见坑：1.缩减时丢失末尾数据：size 小于当前数组长度时，末尾元素会被直接丢弃而不会触发任何警告，新手常误以为删除的是"无用的"元素，实际上是按索引顺序从末尾截断，务必在缩减前确认重要数据已存储在数组靠前的位置，2.误用简短语法覆盖 value：简短写法 resize_array = { array_name = 3 } 无法指定 value，新增元素固定为 0；若业务逻辑要求新元素为特定默认值（如 -1 表示"空槽"），必须使用完整的花括号语法，否则后续 check_variable 判断会因默认值不符预期而出错。scope:any，target:none。
resize_temp_array = 调整临时数组的大小。resize_temp_array常用于动态数组管理场景，例如在循环筛选国家或省份后，需要将结果集裁剪到固定数量，或预先扩展数组为后续批量赋值腾出空间。典型场景如构建"随机选取 N 个候选目标"的逻辑：先填充数组，再用此命令截断至所需长度。列如：将临时数组 candidate_array 截断为前 3 个元素resize_temp_array = {array = candidate_array size = 3} # 简写形式：直接将 candidate_array 调整为 5 个元素（新增元素默认为 0）resize_temp_array = { candidate_array = 5 }。常见坑：1.误用 value 字段的时机：value 只在数组扩大时对新增元素生效，若新 size 小于原数组长度，末尾元素会被直接删除，value 不起任何作用——新手常误以为 value 会对现有元素进行批量重置，2.混淆临时数组与持久数组：resize_temp_array 只能操作 temp array（临时数组），若错误地填入普通变量数组名，脚本不会报错但效果不会生效，应改用 [resize_array](/wiki/effect/resize_array) 处理持久数组。scope:any，target:none
round_temp_variable = 对临时变量进行四舍五入。round_temp_variable常用于经济、人口或战斗计算场景中，当你通过乘除法得到一个带小数的临时变量后，需要将其取整以便后续赋值或显示时使用。例如计算某国工业产出的平均值、按比例分配资源点数时，往往需要先计算再取整，避免浮点数污染后续逻辑。列如：# 计算平均工厂数并取整set_temp_variable = { avg_factories = total_factories }divide_temp_variable = { avg_factories = num_states }round_temp_variable = avg_factories add_to_variable = { final_output = avg_factories }。常见坑：1.误用于永久变量：round_temp_variable 只能作用于 temp_variable（临时变量），若想对普通变量取整应使用 [round_variable](/wiki/effect/round_variable)，混用会导致脚本报错或静默失效，2.取整时机错误：在连续运算链中过早取整会丢失精度，例如先取整再做乘法，结果与预期偏差可能很大，应当在所有算术操作完成后的最后一步再调用取整。scope:any，target:none。
round_variable = 对常规变量进行四舍五入。round_variable常用于需要将经过复杂数学运算（乘除、百分比换算等）后产生小数的变量整理为整数的场景，例如计算某国的工厂产出分成、人口配额或资源分配比例后对结果取整，避免后续比较或显示时出现浮点误差。列如：# 例：根据工业值的 30% 计算奖励，取整后再使用set_variable = { var = reward_amount value = industrial_capacity_factor }multiply_variable = { var = reward_amount value = 0.3 }round_variable = reward_amount # 此后 reward_amount 已是整数，可安全用于比较或赋值。常见坑：1.对临时变量用错命令：round_variable 只作用于持久变量（variable），若要对 temp_variable 取整必须改用 round_temp_variable，否则脚本不会报错但也不会有任何效果，极难排查，2.误以为取整是向下截断：HOI4 的 round_variable 执行的是四舍五入而非直接向下取整（floor），若业务逻辑需要严格的向下取整，应先用 modulo_variable 减去余数再操作，不能直接依赖 round_variable 替代地板除。scope:any，target:none。
set_temp_variable_to_random = 将临时变量设置为指定范围内的随机数值。set_temp_variable_to_random常用于需要引入随机性的事件或决策场景，例如随机化某国的资源产出、随机决定事件伤害数值、或在循环中为每次迭代生成不同的随机权重。以下示例展示了在事件中随机生成一个整数伤害值并扣除人力：immediate = {set_temp_variable_to_random = {var = random_casualties min = 10 max = 51 integer = yes}add_manpower = {value = random_casualties multiply = -1}custom_effect_tooltip = random_casualties_tt}。常见坑：1.混淆简写与块语法的 min/max 默认值：使用简写形式（直接赋变量名）时，范围固定为 [0, 1)，如果直接用于整数场景而不加 integer = yes 和自定义区间，几乎永远只会得到 0，需改用完整块语法并显式声明 min、max、integer，2.max 值是开区间上界，无法取到：新手常误以为 max = 10 会产生包含 10 的结果，但实际范围是 [min, max)，若需要整数结果包含 10，应将 max 设为 11。scope:any，target:none。
set_variable_to_random = 将常规变量设置为指定范围内的随机数值。set_variable_to_random常用于mod中需要引入随机性的场景，例如随机化某个国家的初始资源储量、随机决定某事件的数值奖励，或是为AI行为添加不可预测的权重。下面示例演示在一个事件中随机给玩家分配 5~10 之间的整数补给加成值：country_event = {id = my_mod.1 immediate = {set_variable_to_random = {var = random_supply_bonus min = 5 max = 10 integer = yes}add_to_variable = {var = supply_stockpile value = random_supply_bonus}}}。常见坑：1.max 值是开区间：范围是 [min, max)，也就是说结果永远取不到 max 本身。若希望整数结果包含 10，应将 max 设为 11 而非 10，否则 integer = yes 时最大只会生成 9，2.忘记 integer = yes 导致浮点数污染：默认返回浮点数，若后续脚本用该变量做除法或显示给玩家看，小数部分可能引发意外的数值错误或本地化显示问题，需要明确声明 integer = yes 或事后用 [round_variable](/wiki/effect/round_variable) 取整。scope:any，target:none。
subtract_from_temp_variable = 从临时变量中减去数值、变量或数学表达式。subtract_from_temp_variable常用于需要在单次事件或focus执行块内做临时数值计算的场景，例如计算两个数值的差值、累减循环计数器，或在不污染持久变量的前提下推导中间结果。由于 temp variable 在脚本作用域结束后自动销毁，这个命令特别适合"用完即弃"的逻辑链。列如：# 示例：计算某国剩余可用建设点（总建设点减去已用点）set_temp_variable = { var = available_slots value = total_construction_slots }subtract_from_temp_variable = {var = available_slots value = used_construction_slots}if = {limit = { check_variable = { available_slots > 0 } }add_to_variable = { var = bonus_civilian_factories value = available_slots }}。常见坑：1.直接对未初始化的 temp variable 做减法：若目标 var 从未被 set_temp_variable 或 add_to_temp_variable 赋过值，其初始值为 0，减法会得到负数而不是报错，导致后续逻辑静默出错，难以排查，2.混淆 temp variable 与普通 variable 的作用域：temp variable 仅在当前作用域链内有效，若在 hidden_effect 或嵌套 scope 中设置后又试图在外层读取，值已不存在；此时应改用 subtract_from_variable 操作持久变量。scope:any，target:none。
subtract_from_variable = 从常规变量中减去数值、变量或数学表达式。subtract_from_variable常见于动态资源管理系统，例如自定义"国家积分"或"政治资本"机制，在玩家选择某个option时扣减对应变量值。配合tooltip参数可以向玩家直观展示扣减前后的数值变化，提升 mod 的 UI 友好度。列如：# 玩家选择"发动宣传攻势"时扣减政治资本subtract_from_variable = {var = political_capital value = 25 tooltip = tt_propaganda_cost  # 本地化文本中含 LEFT/RIGHT 标记 }。常见坑：1.忘记初始化变量就直接扣减：若目标变量尚未被 set_variable 或 add_to_variable 赋予初始值，游戏会将其视为 0 后再减，导致出现非预期的负值；应在 on_startup 或国家 focus 完成时确保变量已被初始化，2.var 填写了不存在的变量名或拼写错误：HOI4 脚本对变量名不做强制校验，拼错后既不报错也不生效，排查时极难发现；建议统一用命名前缀（如 mymod_capital）并在整个 mod 内保持一致。scope:any，target:none。
while_loop_effect = 只要内部的trigger条件为真，就持续循环执行内部效果。while_loop_effect适合需要动态次数迭代的场景，例如持续消耗某个变量直到归零、或反复向数组追加元素直到满足条件。典型用途包括：按每日物资库存逐步扣减、不断累积计数直到达到阈值等，核心优势在于循环次数由触发器实时决定而非写死。列如：每轮减去10点，直到变量my_counter降至0以下 while_loop_effect = {limit = {check_variable = { var = my_counter value > 0 }}subtract_from_variable = { var = my_counter value = 10 }}。常见坑：1.忘记在循环体内改变 limit 所依赖的变量，导致条件永远为真形成死循环，游戏进程挂起甚至崩溃；务必确认每次迭代都会推动变量向令 limit 为假的方向变化，2.误以为 break 是关键字而直接写 break = 1，实际上 break 的值是一个临时变量名（默认名为 break），需要用 set_temp_variable = { break = 1 } 来赋值才能生效，直接写 break = 1 会被解析为字段赋值而非中断循环。scope:any，target:any。
log = 输出控制台日志。
is_debug = 检查调试模式。
六、 核心效果与国家状态
has_elections = yes/no = 检查选举状态。
is_major = yes/no = 检查是否为主要国家。
set_major = =yes/no = 设置主要国家。set_major常用于历史事件或国策脚本中，将原本工业不足以自动成为主要国家的国家强制提升为大国地位，例如让丹麦、荷兰等小国在特定事件触发后获得主要国家的外交权重与AI关注度。scope:COUNTRY，target:none。
is_faction_leader = yes/no = 检查是否为阵营领导人。is_faction_leader常用于判断某国是否为阵营领袖，从而解锁专属决议、国策或顾问——例如只有阵营领袖才能发动联合宣战或主导外交行动。在科技共享、派系影响力等系统中，也经常用它来区分领袖与普通成员的不同逻辑分支。scope:COUNTRY，target:none。
SOV_is_major_not_original_sov = 不知道为什么能用tag，不知此代码作用。
set_global_flag = 名字 = 添加全球标记
set_global_flag = { flag = 添加全球标记 value = 1 days = 天数 } = 添加限时全球标记
clr_global_flag = 名字 = 移除全球标记
set_country_flag = 名字 = 添加国家标记
set_country_flag = { flag = 添加国家标记 value = 1 days = 天数 } = 添加限时国家标记
clr_country_flag = 名字 = 移除国家标记
has_global_flag = 要求有的全球标记名称，( 加NOT = { } 就是要求没有有全球标记 )
has_country_flag = 要求有的国家标记名称，( 加NOT = { } 就是要求没有国家标记 )
add_ideas = 添加民族精神。
remove_ideas = 移除民族精神。
swap_ideas = { } = 替换民族精神（含 remove_idea, add_idea）。
add_timed_idea = { } = 添加限时民族精神（含 idea, days）。
modify_timed_idea = 暂时不知道。modify_timed_idea 常用于事件或决策中动态调整某个限时国策/理念的剩余时间，例如在完成某项国策后延长 buff 的持续时间，或通过负值惩罚加速移除某个临时增益。典型场景包括：玩家触发某个外交事件后，作为奖励给本国正在计时的战时动员令额外续期数天。列如：country_event = {id = my_mod.10 option = {name = my_mod.10.a # 玩家选择"接受援助"时，延长战时动员令30天 modify_timed_idea = {idea = war_mobilization_bonus days = 30}}option = {name = my_mod.10.b # 玩家选择"拒绝"时，因内部压力缩短该理念剩余时间 modify_timed_idea = {idea = war_mobilization_bonus days = -15}}}。scope:COUNTRY，target:none。
add_dynamic_modifier = { } = 添加动态修正。add_dynamic_modifier常用于需要根据变量动态调整数值的场景，例如根据某国工业水平或资源量实时缩放增益/减益、为特定国家或州添加限时debuff（如战争破坏、封锁惩罚）等。它与静态add_state_modifier/add_ideas的核心区别在于modifier的数值来自变量，可随游戏进程实时变化，列如：省份id42 = {add_dynamic_modifier = {modifier = war_damage_modifier scope = GER days = 60}}。scope:STATE, COUNTRY, CHARACTER, SPECIAL_PROJECT，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。

---

### 修饰符语法：targeted_modifier（对特定国家生效的修饰符）

**适用场景**：当修饰符只对某个/某几个特定国家生效时，必须用 `targeted_modifier` 包裹，不能直接写在普通 modifier 块里。

**哪些修饰符需要用 targeted_modifier**：
- `cic_to_target_factor` / `mic_to_target_factor` — 宗主国从傀儡国抽工厂比例
- `extra_trade_to_target_factor` — 对目标国额外贸易资源
- `trade_cost_for_target_factor` — 对目标国贸易成本折扣
- `attack_bonus_against_a_country` / `defense_bonus_against_a_country` — 对特定国家攻防加成
- 所有带 `_to_target_` 或 `_against_a_country` 后缀的修饰符

**正确写法**：
```pdx
some_national_spirit = {
    modifier = {
        # 普通修饰符直接写
        stability_factor = 0.1
        
        # 对特定国家生效的修饰符，必须用 targeted_modifier 包裹
        targeted_modifier = {
            tag = SOU
            cic_to_target_factor = 0.25
            mic_to_target_factor = 0.6
            extra_trade_to_target_factor = 0.8
            trade_cost_for_target_factor = -0.8
        }
        
        # 要对多个国家生效，就写多个 targeted_modifier 块
        targeted_modifier = {
            tag = YHW
            attack_bonus_against_a_country = -0.1
            defense_bonus_against_a_country = -0.1
        }
    }
}
```

**注意**：
- 一个 `targeted_modifier` 块只能对应一个 `tag`，要对多个国家生效就写多个块
- 不能在一个 targeted_modifier 里写两个 tag
- 普通修饰符（如 stability_factor、production_speed_factor）直接写在 modifier 块里，不用 targeted_modifier

remove_dynamic_modifier = { } = 移除动态修正。remove_dynamic_modifier常用于事件或决议到期时清除之前挂载的动态加成，例如移除因某国签订条约而获得的临时军事加成，或在角色死亡/离职时清理挂在该角色身上的特定动态修正。下面示例演示当一项决议完成后，移除挂在德国上的某个动态修正：#在option或complete_effect块中 GER = {remove_dynamic_modifier = {modifier = ger_rearmament_bonus scope = GER  # 若当初 add_dynamic_modifier 时传入了 scope，此处必须对应 }}。scope:STATE, COUNTRY, CHARACTER, SPECIAL_PROJECT，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_dynamic_modifier = { } = 检查动态修正。has_dynamic_modifier常用于检测某个国家、州或角色当前是否附带了特定的动态修正器，从而决定后续focus/decision/event的可用性或触发条件。例如，在一个经济危机系统中，只有当国家已被施加"经济崩溃"动态修正器时，才允许玩家触发救援决议：available = {has_dynamic_modifier = economic_collapse_modifier}。若该修正器带有target scope（即创建时指定了目标国家），则需要使用带scope字段的写法来精确匹配：trigger = {has_dynamic_modifier = {modifier = foreign_pressure_modifier scope = USA}}。scope:STATE, COUNTRY, CHARACTER，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_political_power = 增加政治点数。add_political_power是国家获得/失去政治点数最直接的手段，常见于国策完成奖励、决议代价、事件选项等场景。scope:COUNTRY，target:none。
add_stability = 增加稳定度。add_stability最常用于国策、事件选项或决议完成后奖励玩家的稳定度，也常用于惩罚场景（传入负值）来模拟政治危机或战败冲击。scope:COUNTRY，target:none。
add_war_support = 增加战争支持度。add_war_support常用于国策、事件或决策中，模拟战争宣传、重大胜利或外交危机对国内备战热情的影响。例如在一场国策完成后奖励战争支持度，或在敌国对本国宣战时通过事件触发一波民心提振。scope:COUNTRY，target:none。
add_manpower = 增加国家人力。add_manpower常用于国策、决议或事件中为某国补充兵源，例如在战时动员决议完成时奖励一批人力，或在州级事件中为特定州增加本地人力储备。在STATE scope下使用时，人力会绑定到该州，随该州归属变化而转移，适合模拟地方征兵或殖民地补充兵力的场景。scope:STATE, COUNTRY，target:none。
add_popularity = { 内有ideology popularity } = 增加意识形态支持率。add_popularity常用于国策、事件或决议中动态调整国内意识形态格局，例如在政治路线焦点完成时提升特定意识形态的支持率，或在内战事件触发时削弱/强化某一派系的民意基础。scope:COUNTRY，target:none。
set_rule = { } = 设置国家底层规则。set_rule常用于国策、决策或事件中，临时或永久地限制某个国家的行为，例如傀儡国无法主动宣战、特定意识形态政权被强制锁定某些外交行为。与clear_rule配合可实现"解锁"机制，适合做任务链中的阶段性限制，列如:某国签署和平协议后，暂时无法宣战country_event = {option = {name = peace_treaty.1.aset_rule = {desc = PEACE_TREATY_NO_WAR_DESC can_not_declare_war = yes}}}。scope:COUNTRY，target:none。
clear_rule = 清除set_rule设置的规则。子块内容必须与set_rule时完全一致，否则静默失败。clear_rule常用于国策、事件选项或决议的后续逻辑中，用来撤销之前通过set_rule施加的行为限制，例如在外交危机缓和后解除宣战禁令，或在特定任务结束后恢复国家的正常行动能力。注意该effect的参数写法与set_rule完全镜像，填写你想要清除的那条规则即可，列如：clear_rule = {can_not_declare_war = yes}。scope:COUNTRY,target:none.
has_elections = 检查选举状态。has_elections常用于政治体制相关的focus或decision中，判断某个国家当前是否处于允许选举的政治状态，从而决定是否触发选举事件、政党切换或民主改革路线。例如在一个民主化mod中，可以用它限制某些政治权力奖励只在有选举的国家才能获得：available = {has_elections = yes has_government = democratic}。scope:COUNTRY，target:any。
play_song = 播放音乐。
sound_effect = 播放音效。
add_named_threat = { } = 添加命名紧张度。add_named_threat常用于事件或决策中，让某个国家的行为向全世界施加"威胁值"，从而触发其他国家的AI反应或联盟警觉机制。例如在扩张性国策或宣战事件中，为侵略方附加有具体名称标签的威胁，便于后续用该名称做条件判断或显示在tooltip中，列如：country_event = {id = my_mod.101immediate = {add_named_threat = {threat = 2 name = my_mod_aggressive_expansion}}}。scope:COUNTRY，target:none。
set_demilitarized_zone = yes/no = 该省份成为非军事区。set_demilitarized_zone常用于和平条约mod、战后结算事件或条件触发的外交系统中，将特定州设为非军事区以模拟真实历史协议（如莱茵兰非军事化）。也可在scripted_effect里批量处理多个州，实现"大国强制解除武装"类玩法，列如：在和平事件option中，将某州设为非军事区option = {name = peace_event.1.a # scope 已为目标 STATE set_demilitarized_zone = yes set_occupation_law = dmz_administration}。scope:STATE，target:none。
build_railway = { } = 铺设铁路（铁路沿线地块代码）（含 path）。build_railway常用于战役事件或国策完成后，在指定区域自动铺设铁路基础设施，例如模拟"大基建计划"或战时后勤保障场景。也可在占领事件中，根据控制方的阵营关系选择性地在友军领土上修建铁路网络，列如：国策完成后，在两州之间自动寻路修建一级铁路，仅限盟友领土complete_national_focus = {effect = {build_railway = { level = 1 build_only_on_allied = yes fallback = yes start_state = 42 target_state = 67 controller_priority = {base = 1 modifier = {is_ally_with = ROOT add = 5}}}}}。scope:any，target:any。
upgrade_intelligence_agency = 升级情报机构。
play_song = / sound_effect = 多媒体音频控制。play_song = 用于在事件触发时播放指定的背景音乐曲目；sound_effect = 用于触发特定的游戏短音效（如广播声、爆炸声、电报声）。
自定义效果名 = yes / 自定义条件名 = yes = 调用代码宏（Macro）,执行底层文件（如common/on_actions或自定义的effect文件）中预先定义好的代码块宏。用于简化重复逻辑，将数百行的复杂效果封装为一个单词调用。
add_command_power = 增加国家的指挥点数。
add_cic = 增加国家的民用工厂储备资金（CIC Bank）。add_cic常用于国策、决议或事件中为目标国家注入或消耗民用工业能力资金，例如科研投入、战后重建援助或经济制裁惩罚等mod场景。在多国援助框架中也可通过scope切换对盟友批量拨款，列如：国策：completion_reward = {add_cic = 300 add_cic = -50  # 行政损耗 }，事件中对指定国家变量拨款country_event = {option = {name = EXAMPLE.1.a var:aid_recipient = {add_cic = 150}}}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_breakthrough_points = 为国家研究实施的一个增加突破点数。
add_faction_initiative = 为当前国家所在阵营增加主动权点数。
add_mastery = 增加学说掌握度（Doctrine Mastery）。
set_fuel = 直接设置国家的燃料绝对数值。
set_fuel_ratio = 设置国家当前燃料占其总容量的比例（0.0 到 1.0）。
is_subject = yes/no。is_subject常用于判断某国是否处于附庸/傀儡状态，从而在focus tree、决策或事件中限制宗主国独立行动的国家无法触发特定选项。scope:COUNTRY，target:any。
is_subject_of = 检查附属状态。is_subject_of常用于附庸/傀儡关系的条件检查，例如在决策或国策中判断某国是否为特定宗主国的附庸，从而解锁或限制特定的外交选项。典型场景包括：宗主国为其附庸提供援助的决策available检查，或附庸国寻求独立时的触发条件，列如：附庸国申请独立的决策可用条件示例available = {is_subject_of = ROOT # 检查执行国是否为 ROOT 的附庸 NOT = { has_autonomy_state = autonomy_free }}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
is_puppet = yes/no =是傀儡。is_puppet常用于判断当前国家是否处于傀儡状态，从而限制某些国策、决策或事件的触发——例如阻止傀儡国发动独立战争的决策，或在傀儡国解放后才开放某条科技路线。scope:COUNTRY，target:any。
is_puppet_of = 暂时不知道。is_puppet_of常用于傀儡国独立事件、自治度相关决策或宗主国专属焦点的限制条件，例如判断某国是否处于从属关系从而触发"争取独立"的剧情链。也常见于宗主国side的focus available块，用来确认目标国仍处于傀儡状态再解锁相关选项，列如：某国尝试通过决策脱离傀儡状态 available = {is_puppet_of = FROM   # 当前国家确实是 FROM 的傀儡才可触发 has_stability > 0.6}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
pc_is_puppeted = 暂时不知道。在和平会议mod或傀儡独立事件中，常用此trigger判断某国是否处于傀儡状态，从而决定是否触发解放事件或给予特定idea。例如在傀儡国反抗独立的focus中限制该选项仅对傀儡国可用：available = {CZE = {pc_is_puppeted = yes}}。scope:COUNTRY，target:none。
pc_is_puppeted_by = 暂时不知道。在和平会议mod或傀儡体系相关的focus/decision中，常用此trigger来检查某国是否已成为特定宗主国的傀儡，从而决定是否触发后续剧情或限制某些选项。例如在捷克斯洛伐克相关的mod事件中，判断CZE是否被GER傀儡化来决定是否提供援助选项：available = {CZE = {pc_is_puppeted_by = GER}}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
七、 领土、省份与地图
europe = 欧洲
north_america = 北美洲
south_america = 南美洲
africa = 非洲
asia = 亚洲
middle_east = 中东
add_state_core = 添加核心地区
add_state_claim = 添加地区宣称
set_capital = 省份代码 = 设置首都。set_capital常用于剧本事件或国家国策中迁都场景，例如某国在战争中失去本土后将首都迁往海外省份，或大国完成统一后将首都迁至历史名城。配合remember_old_capital = no可以彻底放弃旧首都记忆，适合政权更迭类mod。列如：completion_reward = {set_capital = {state = 526 remember_old_capital = no}}。常见坑：误将remember_old_capital设为no后反悔：该字段一旦设为no且存档后，旧首都信息将永久丢失，游戏无法自动恢复；若后续事件逻辑依赖"旧首都 state"做判断，将出现意料之外的结果，建议非必要保持默认值yes。scope:COUNTRY，target:none。
transfer_state = 转移省份所有权与控制权。transfer_state最常用于和平谈判、事件触发领土变更、以及焦点树中的领土奖励场景——例如在一个国家完成某个国策后将特定州份转交给盟友或自身。值得注意的是，该effect会同时更新owner和controller，无需额外手动设置控制权。列如：completion_reward = {42 = { transfer_state = ROOT }}。常见坑：1.Scope 用反：transfer_state 的 scope 是接收国（COUNTRY），而不是州本身——初学者容易误以为应该写在州 scope 下，实际正确写法是 <state_id> = { transfer_state = RECEIVER_TAG } 或在接收国 scope 下写 transfer_state = <state_id>，搞混方向会导致脚本静默失效或转交给错误国家，2.忽略核心与合规度：转移州份后原主国的核心不会自动移除，接收国也不会自动获得核心，若不配合 add_state_core / 移除旧核心等操作，游戏内会出现占领惩罚或 AI 立即反目的非预期行为。scope:COUNTRY，target:none。
OWNER = 暂时不知道
set_state_controller_to = 将指定州的控制权转移给给定国家。set_state_controller_to常用于解放战争、傀儡国建立或事件触发后将某省份的实际控制权交给特定国家，而不改变其主权归属。例如在和平协议脚本或内战事件中，将某地区的控制权划拨给新生政权： random_core_state = {limit = { is_controlled_by = ROOT } set_state_controller_to = REB}。scope:STATE，target:THIS。
set_state_owner_to = 将指定州的所有权（主权）转移给给定国家。set_state_owner_to常用于事件或决议触发领土转让的场景，例如和平谈判后将某省份移交给指定国家，或在内战/分裂事件中动态重新分配领土归属。注意它只改变所有权（owner），不自动改变控制权（controller），如需同步控制权需额外处理。scope:STATE，target:THIS。
set_state_owner = 设置省份所有者（转移主权）。set_state_owner常用于领土转让、和平谈判结果模拟或剧本事件中强制改变某省份的归属国，例如让一个国家在事件触发后将特定州划归另一个国家COUNTRY scope下，通过 = { id = <state_id> owner = tag }的形式指定目标州。scope:COUNTRY，target:none。
set_state_controller = 要控制的省份代码(仅在战时会成为控制者，战争结束会还给拥有者，和平时期无效)。set_state_controller常用于领土转让、内战分裂或剧本事件中强制将某个州的控制权交给指定国家，而不触发完整的战争占领逻辑。例如在和平协议替代事件或起义mod中，可以让某国瞬间"接管"特定地块：。注意该effect本身写在COUNTRY scope下，但实际调用时需要先切入对应的STATE scope（如用州ID或 every_controlled_state）来指定目标州省份id = {set_state_controller = TAG}。scope:COUNTRY，target:none。
transfer_state_to = 转移省份所有权（常用于释放/割地）。transfer_state_to最常见于领土重组事件或国策完成时，将某地区的所有权与控制权同时移交给目标国，例如制作独立运动、傀儡解放或战后和平谈判mod时批量转让核心省份。下面示例演示在一个焦点完成效果中，将波兰的所有核心州转交给新生的波兰政权：POL = { every_core_state = {limit = { is_owned_by = GER } transfer_state_to = POL } }。scope:STATE，target:THIS。
add_core_of = 添加核心领土。add_core_of常用于领土扩张类，当一个国家通过事件、决议或战后和平谈判获得某个州时，同步赋予该国对此州的核心，以消除因非核心领土带来的整合惩罚。#在STATE scope内执行，省份id = { add_core_of = tag }，也可配合set_state_owner_to一并使用，在同一事件中完成领土转移与核心赋予。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
remove_core_of = 移除核心领土。在STATE scope下执行。省份id = {remove_core_of = tag}。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_claim_by = 添加领土宣称。# 在 STATE scope下执行，省份id = {add_claim_by = ROOT}，也可与every_neighbor_state配合批量处理相邻州，令某国一次性对所有邻接州声索主张，适合构建势力范围扩张的动态逻辑。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
remove_claim_by = 移除领土宣称。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
is_core_of = 检查核心领土。常用于判断某个州是否属于特定国家的核心领土，在领土主张、和平谈判、决策可用性等场景中频繁出现。列如any_neighbor_state = {is_core_of = ROOT is_owned_by = FROM}。scope:STATE。target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
is_claimed_by = 检查领土宣称。is_claimed_by常见于领土争端、外交事件或决策的可用条件判断中，用于检测某个州是否已被指定国家宣示主权，从而触发相应的外交警告、战争借口或AI行为逻辑。例如，可以在一个决策的available块中限制"只有当本国已对目标州拥有宣称时才能执行":available = {132 = {# 进入对应 state scope is_claimed_by = GER}}。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
owns_state = 检查拥有省份。owns_state常用于领土条件判断场景，例如某国完成特定国策或决议的前提是已经拥有目标州，或者用来检测玩家是否已收复失地再触发事件奖励。下面示例中，只有当国家同时拥有两个关键州时，才允许激活某项决议：available = {owns_state = 42 # 法兰西岛 owns_state = 64 # 普罗旺斯 }。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, CAPITAL。
controls_state = 检查控制省份。注意它检查的是控制权而非所有权，适合处理战时临时占领的逻辑。scope:COUNTRY。target：THIS, ROOT, PREV, FROM, CAPITAL。
is_controlled_by = 检查被控制状态。is_controlled_by常用于占领与傀儡相关的决议或事件中，判断某省份/地区当前是否由特定国家实际控制（而非仅仅拥有主权）。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
is_fully_controlled_by = 检查完全控制状态。is_fully_controlled_by常用于占领/解放事件或决策中，检验某个州是否已被某国完整控制（即所有省份均在同一国控制下）。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
is_owned_and_controlled_by = 检查拥有且控制状态。is_owned_and_controlled_by常用于抵抗运动、占领法、合规度等系统的条件判断，确保某个州同时被目标国家拥有且控制（而非仅占领）才触发逻辑。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_full_control_of_state = 暂时不知道。has_full_control_of_state常用于判断玩家或AI国家是否对某州拥有完全控制权（即控制方与拥有方一致且无抵抗），适合在决策、国策或任务可用条件中限制触发时机。scope:COUNTRY。target:THIS, ROOT, PREV, FROM, CAPITAL。
every_state = { } = 逐一检查所有省份。every_state常用于mod中批量修改满足特定条件的地块，例如在事件触发时对所有被某国控制且驻有抵抗力量的州同时降低抵抗度，或在战后和平脚本里对胜利者核心的所有州进行移交。scope:any，target:none。
every_state_division = 暂时不知道。every_state_division常用于mod中对某州内所有部队批量施加状态变化，例如在一场州级事件后削弱防守部队组织度、替换师团模板，或在占领/解放事件中摧毁特定阵营的驻守单位。配合limit可以精确筛选满足条件的师团，避免误伤友军。# 在一个 STATE scope 事件中，摧毁该州内所有敌方（非控制国）的弱小单位。state_event = {id = my_mod.1immediate = {every_state_division = {limit = {unit_strength < 0.3}destroy_unit = yes}}}，若只想随机处理其中几支部队，可加 random_select_amount = 2，只对2支随机师团执行效果，适合模拟局部突袭场景。scope:STATE，target:CAPITAL。
random_state = { } = 随机选取省份。random_state常用于mod中的随机事件或决议效果，例如在全国随机挑选一个满足条件的州省添加建筑、资源或触发特定事件，避免效果每次都落在同一固定地点。配合prioritize可以优先选取特定州省（如首都、关键工业区），使逻辑更可控，prioritize = { 113 114 }。scope:any，target:none。
random_state_division = 暂时不知道。random_state_division常用于mod中对某个州内的随机一支部队执行特殊效果，例如战场事件触发时给某州的部队添加指挥官特质、削减组织度或更换模板。典型场景包括：某省份遭受轰炸后随机降低一支驻守部队的组织度，或剧本事件中随机为一支精锐部队授勋。# STATE scope 下，对某州内满足条件的随机一支部队执行效果random_state_division = {limit = {unit_strength > 0.5}set_unit_organization = 0.3 tooltip = random_state_division_tt}。上例在当前州内找到一支强度超过50%的部队，将其组织度设为30%，并用自定义tooltipkey覆盖提示标题。scope:STATE，target:CAPITAL。
any_state = { } = 检查任意省份。any_state常用于判断地图上是否存在满足特定条件的州,例如检查敌方是否控制了某片资源丰富或具有战略意义的地区,从而触发决策或事件。典型场景包括：验证某个国家是否拥有至少一个沿海州、是否存在抵抗值超过阈值的占领地等。any_state = {is_controlled_by = GER has_active_resistance = yes }#示例：判断是否存在任何一个属于 ROOT 核心且当前未被 ROOT 控制的州any_state = {is_core_of = ROOT NOT = { is_controlled_by = ROOT }is_coastal = yes}。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_state_in = 暂时不知道。any_state_in常用于检查某大洲或战略区域内是否存在满足特定条件的省份，例如判断欧洲大陆上是否有任意一个州已被某国占领、达到特定顺从度阈值，或拥有某种建筑。典型场景包括：触发大陆解放决议的可用条件、判断某区域内是否存在抵抗活动等。# 检查欧洲是否存在任意一个被玩家控制且顺从度低于50的州 available = {any_state_in = {continent = europe is_controlled_by = ROOT compliance < 50 }}。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_state_of = 暂时不知道。any_state_of常用于检查一组指定地块中是否有任何一个满足特定条件，例如判断某个战略区域内是否存在被敌方控制或发生抵抗的州，适合用于事件触发条件或决议的available块。也可配合脚本常量批量检查某一文化/势力相关的州集合，避免逐一枚举。# 检查一组核心工业州中是否有任何一个不被我方完全控制available = {any_state_of = {target = { 42 57 1992 }NOT = {is_fully_controlled_by = ROOT}}}。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
every_core_state = 所有核心省份。
owns_any_state_of = 暂时不知道。owns_any_state_of常用于检查某国是否控制了某一地区的至少一个省份，典型场景包括：判断玩家是否已占领足够的领土以解锁后续决策、国策或事件。例如可以用它判断是否持有核心地区任意一州来触发下一阶段任务。列如：available块：只要持有目标列表中任意一个州就可以激活available = {owns_any_state_of = {619#开罗 454# 巴格达 679# 大马士革}}。scope:COUNTRY，target:none。
every_owned_state = { } = 逐一检查拥有省份。every_owned_state常用于战争结束后对战胜国所有领土批量执行操作，例如清除flag、设置建筑等级或转移核心；也用于游戏开局初始化，对特定国家的全部州批量添加资源或合规度。scope:COUNTRY，target:none。scope:COUNTRY，target:none。
every_controlled_state = { 内可有display_individual_scopes = yes/no } = 逐一检查控制省份。every_controlled_state常用于事件或决策中批量修改所有受控州的属性，例如在占领事件中统一提升顺从度、降低抵抗度，或在战争胜利后为所有控制州添加建筑。也常用于mod中初始化阶段对某国所有控制州批量打标记或改变分类，列如：every_controlled_state = {limit = {is_controlled_by = tag resistance > 20}add_resistance = -10 add_compliance = 5}。scope:COUNTRY，target:none。
any_owned_state = { } = 检查任意拥有省份。any_owned_state常用于判断某国是否拥有至少一个满足特定条件的州，例如检测是否持有某资源州、某核心州，或是否存在服从度未达标的占领区，从而触发事件、决策或国策分支，列如：检查该国是否拥有至少一个存在抵抗活动且不受其完全控制的州，trigger = {any_owned_state = {has_active_resistance = yes NOT = { is_fully_controlled_by = ROOT }}}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
random_owned_state = { } = 随机选取拥有省份。random_owned_state常用于需要在玩家/AI所有州中随机挑选一个执行操作的场景，例如随机为一个本国州添加建设项目、随机爆发抵抗活动，或在某类满足条件的州中随机触发事件。prioritize子块可以优先考虑特定州，避免完全随机带来的不可控性。scope:COUNTRY，target:none。
random_owned_controlled_state = { } = 随机选取拥有且控制的省份。random_owned_controlled_state常用于国家事件或决策中，对己方实际掌控的某块随机州施加效果，例如在战时随机一个州内建造工事、增加人力或添加修正。配合prioritize可优先从指定州中抽取，适合"优先强化核心工业州"之类的设计。scope:COUNTRY，target:none。
all_controlled_state = { } = 检查所有控制省份。all_controlled_state常用于判断某国是否已将其控制的所有州都建设到特定等级、达成特定合规度或满足特定类别条件，例如在胜利条件事件或国策完成检测中验证"全境已稳固占领"。它在限制决策可用性（available）或国策完成条件（completion_reward前的available）时尤为实用，列如：all_controlled_state = {compliance > 50}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_controlled_state = { } = 检查任意控制省份。any_controlled_state常用于检测某国是否控制了至少一个满足特定条件的州，例如判断是否占领了工业重镇、特定资源州或核心州，以此触发事件或解锁决议。典型场景包括：占领条件、战时补给判断、成就/决议的available块，列如：该国控制至少一个沿海州，any_controlled_state = {is_coastal = yes}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
num_of_controlled_states <> = 检查省份数量。num_of_controlled_states常用于判断一个国家是否扩张到足够规模，从而解锁特定决策、国策奖励或事件分支。例如在mod中，可以用它限制某个强化focus只有当玩家实际掌控足够数量的地块时才可用，available = {num_of_controlled_states > 19}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
state_is_fully_controlled_by_ROOT_or_subject = 检查省份完全控制状态。#不知能不能用。判断当前省份是否被当前国家（ROOT）或其附属国（Subject）完全控制，且无敌军驻扎。
is_one_state_island = 检查孤岛省份。is_one_state_island常用于判断某个州是否为孤立海岛州，从而在mod中为岛屿地区设计专属决议、特殊建设限制或独特的占领规则。例如，可以限制某些大型工业建筑只允许在非孤立岛屿州建造，或为孤立岛屿提供额外的防御加成决议。scope:STATE，target:any。
has_ROOT_at_least_1_div_in_current_state_scope = 检查省份驻军。#不知能不能用。判断当前省份作用域内，是否部署了当前国家（ROOT）至少1个师（Division）的兵力。用于防止在空虚省份触发某些需要军事保护的决议。
add_contested_owner = 添加争议所有者。为省份添加争议所有者国家，在UI上引发领土争议提示，但不改变实际的所有权和控制权。add_contested_owner常用于领土争端、占领事件或外交危机类mod中，用来表示某国对一个州提出主权主张并进入"争议状态"，例如在战后和平会议脚本或民族自决事件里动态标记争议领土。scope:STATE, COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
region = 指定战略区域。常用于海战mod中模拟某国在特定战略海域布设水雷封锁线，例如在某事件触发后让玩家或AI国家在关键海峡区域增加雷区密度，迫使对手减慢海军推进速度。也适用于剧本式mod中，在战争爆发事件里自动为防守方布置初始水雷防线，营造真实的海防态势。add_mines = {region = 42 amount = 100}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_region_efficiency = 暂时不知道。add_region_efficiency常用于战略区域动态经济系统mod中，比如为某国占领或控制特定战略区域后给予生产效率加成，模拟资源开发或基础设施建设效果。通常在事件或决策的执行块中，以战略区域为scope触发，并通过FROM指向受益国家，列如：add_region_efficiency = {target = FROM  # FROM 为触发该事件的国家}。scope:STRATEGIC_REGION，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
set_state_category = 设置省份类别。set_state_category常用于动态改变省份的发展等级，例如在工业化事件中将偏远地区升级为城市，或在战争破坏事件中将城市降级为废墟。它也适合用于focus树或决策系统中，让玩家通过投资解锁更高建筑槽位上限，列如：every_owned_state = {limit = {has_state_category = large_town is_core_of = ROOT}set_state_category = city add_extra_state_shared_building_slots = 2}。scope:STATE，target:none。
add_extra_state_shared_building_slots = 增加共享建筑槽位。add_extra_state_shared_building_slots常用于奖励玩家占领特定州或完成国策/决议时，为目标州额外增加共享建筑槽位，从而允许在该州建造更多建筑。scope:STATE，target:none。
free_building_slots = { } = 检查空闲建筑槽位。free_building_slots常用于mod中限制某项决议或事件的触发条件——例如只有当某州拥有足够的空闲建筑槽时，才允许玩家触发"扩建工业计划"之类的决策。它也适合用在available块中，防止建筑队列已满时仍能触发施工类effect，从而避免建造被静默忽略，列如：free_building_slots = {building = industrial_complex size > 3}。scope:STATE，target:none。
add_building_construction = { } = 建造建筑。add_building_construction常用于在事件、决策或国策完成时为某个州立即启动建筑工程，而不是直接跳过施工队列瞬间完成建筑，适合模拟"国家投资启动项目"的过程感。scope:STATE，target:none。
damage_building = { } = 破坏建筑。damage_building常用于事件或决策中模拟战争破坏、轰炸后果或破坏行动的剧情效果，例如在间谍行动事件中破坏敌方工业设施。在省级/州级事件触发时，可精确指定目标省份或州，避免影响到整个区域的所有同类建筑，列如：在一个STATE scope的事件中，对指定省份的基础设施造成破坏immediate = {damage_building = {type = infrastructure province = var:sabotage_target_province damage = 1.5 repair_speed_modifier = -0.3}}。scope:STATE, COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_resource = { } = 添加资源。add_resource常用于事件或决策中动态调整某州的战略资源产量，例如科技解锁后增加钢铁/铝产量、或通过有时限的buff模拟临时资源开采协议。注意在COUNTRY scope下使用时必须通过state字段显式指定目标州编号，而在STATE scope下则可省略该字段直接从当前scope读取。列如：add_resource = {type = oil amount = 8 state = 123 days = 60 show_state_in_tooltip = yes}。scope:STATE, COUNTRY，target:none。
remove_resource = { } = 移除资源。remove_resource_rights常用于外交事件或决议中，当资源租借协议到期、关系破裂或国家被吞并时，自动撤销己方对某州的资源开采权。例如在一个"终止资源协议"的事件效果块中：remove_resource_rights = 42 # 42 为目标 state IDadd_political_power = -20。scope:COUNTRY，target:none。
give_resource_rights = { } = 授予开采权。give_resource_rights常用于外交/傀儡事件场景，例如宗主国强迫附庸国签署资源协议，或大国通过事件向小国索取石油、钢铁等战略资源的开采权。下面示例演示德国通过事件获取罗马尼亚（State 76）所有资源权益：country_event = {id = my_mod.1 title = "签署资源协议" option = {name = "接受条件" # 在 GER 的 scope 下执行give_resource_rights = {receiver = GER state = 76 }}option = {name = "仅转让石油开采权" give_resource_rights = {receiver = GER state = 76 resources = { oil }}}}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
remove_resource_rights = 收回开采权。remove_resource_rights常用于外交事件或决议中，当资源租借协议到期、关系破裂或国家被吞并时，自动撤销己方对某州的资源开采权。例如在一个"终止资源协议"的事件效果块中：remove_resource_rights = 42   # 42 为目标 state IDadd_political_power = -20。scope:COUNTRY，target:none。
add_offsite_building = { } = 添加异地建筑。add_offsite_building常用于mod中模拟某国在海外或飞地拥有特殊设施的场景，例如为某国秘密添加核反应堆、雷达站或其他不直接绑定本土州的建筑。典型应用是在国家事件或决策触发时，给玩家AI国家授予一个"幕后"存在的建筑加成，而无需占有具体州省。scope:COUNTRY，target:none。
set_state_name = 修改省份名称。set_state_name常用于动态叙事类mod，例如在事件触发后将某个州的名称改为历史上曾用的地名，或在占领/解放剧本中赋予新政权自定义的行政区划名称。配合state_event可在故事线推进时即时呈现命名变化，增强沉浸感，列如：option = {name = my_event.1.a set_state_name = "新共和国特区"}。scope:STATE，target:none。
reset_state_name = 重置省份名字。reset_state_name常用于动态改名mod中，在某段事件或决议结束后将地块名称恢复为原始状态，避免临时命名"遗留"在地图上。例如在一个占领期间给某州临时起军管名称、占领解除后再还原的场景：every_state = {limit = {has_state_flag = temp_renamed_state}reset_state_name = yes clr_state_flag = temp_renamed_state}。scope:STATE，target:none。
set_province_name = { } = 修改城市名称。set_province_name常用于历史事件或剧本mod中，当某省份因战争、条约或文化变迁而需要更名时（如将德语地名改为波兰语地名）。也可在动态领土事件中，配合国家占领逻辑为前线省份赋予新的战时称呼，列如：set_province_name = {省份下的小地块id = 3210 name = "Neu_Königsberg"}。scope:any，target:none。
reset_province_name = 重置城市名称。reset_province_name常用于动态地名mod中，当某个国家失去省份控制权、或特定事件结束后，需要将之前通过set_province_name自定义的省份名称恢复为本地化文件中的默认名称。例如在一场战争结束的事件选项中恢复被占领省份的名称：option = {name = my_event.1.a #假设当前 scope 已通过触发切换到目标省份reset_province_name = yes}。scope:any，target:none。
set_state_flag = 设置省份标记。
has_state_flag = 检查省份标记。
clr_state_flag = 清除省份标记。
is_island_state = 检查岛屿省份。
impassable = 检查不可通行。
add_province_modifier = 为指定省份内小地块添加静态修正。static_modifiers，必须引用，00_static_modifiers.txt中定义的修正，不能用动态修正名。不写days则永久生效。add_province_modifier常用于事件或决议中为特定省份附加临时或永久的静态修正，例如在战争事件中给某个沿海省份施加"港口封锁"减益，或在决议完成后为含胜利点的省份附加生产加成。示例：为当前州内所有海军基地省份添加一个限时修正：add_province_modifier = {static_modifiers = { naval_blockade_debuff }days = 180 province = {limit_to_naval_base}}。常见坑：1.混淆 static_modifiers 与动态修正：add_province_modifier 只接受在 00_static_modifiers.txt（或对应文件）中定义的静态修正，直接填写 add_dynamic_modifier 使用的动态修正名称会静默失效，不报错但毫无效果，2.忘记 days 导致修正永久残留：不填 days 时修正为永久生效，若事件或决议逻辑没有配套的 remove_province_modifier，该修正将一直存在直到存档结束，在反复触发的循环事件中尤其容易造成修正不断叠加堆积。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_state_modifier = 为州添加静态modifier块。无对应的remove命令，一旦添加无法脚本撤销。需可撤销时应改用add_dynamic_modifier。add_state_modifier常用于占领、战后重建或特殊事件场景，给某个州省动态叠加局部加成，例如殖民地管理mod中给非核心州省增加人力产出，或在战争事件中为某地施加临时工业惩罚。注意它与 add_dynamic_modifier 不同，添加的 modifier 块是一次性写死的静态效果，不依赖变量动态计算。列如：# 事件让某州的非核心人力永久提升state_event = {id = my_mod.1 # ... option = {name = my_mod.1.a add_state_modifier = {modifier = {local_non_core_manpower = 0.2 local_manpower = 0.1}}}}。常见坑：1.作用域错误：add_state_modifier 必须在 STATE scope 下执行，若在 COUNTRY scope 内直接调用而未通过 every_neighbor_state 等进入州域，脚本会静默失败且不报错，新手极易忽视，2.无法移除导致永久叠加：该命令没有对应的 remove_state_modifier，一旦添加便无法通过脚本撤销；若需要可撤销的州省 modifier，应改用 [add_dynamic_modifier](/wiki/effect/add_dynamic_modifier) 配合 [remove_dynamic_modifier](/wiki/effect/remove_dynamic_modifier) 来实现完整的生命周期管理。scope:STATE，target:none。
add_victory_points = 增减省份胜利点数。province填省份ID（省份下的小地块id，并非州本身ID）。负值扣减时注意下限保护。add_victory_points常用于剧情事件或决议中动态增减战略要地的胜利点数，例如占领某省后给予奖励、或因战争破坏而削减某城市的战略价值。在备用地图重绘 mod 中，也常用它来补充新建省份的初始胜利点权重。列如：# 某国完成"重建港口"决议后，为目标港口省份追加胜利点 complete_effect = {add_victory_points = {province = 11603   # 目标港口省份 ID value = 3}}。常见坑：1.省份ID填成州 ID：province 字段需要填写省份（province）的数字 ID，而非州（state）ID，两者数值范围重叠但含义不同，填错会导致效果静默失败或作用到错误地点，务必用地图编辑器或 map/definition.csv 核对，2.负值未测试边界：value 支持负数以扣减胜利点，但若扣减后总值低于 0，游戏行为并不统一（部分版本会截断至 0，部分版本可能产生异常显示），建议配合 [if](/wiki/effect/if) + [check_variable](/wiki/trigger/check_variable) 做下限保护。scope:any，target:any。
construct_building_in_random_province = 在当前作用域国家和省份中，于随机省份设置特定建筑的等级。construct_building_in_random_province适合在事件或决议中，对某个州内的随机一个省份快速放置设施（如机场、雷达站等省级建筑），无需手动指定具体省份 ID，常用于随机化奖励或动态基础设施发展的 mod 场景。下面示例在某事件中让德国的 65 号州随机一省新增一级陆地设施：GER = {65 = {construct_building_in_random_province = {land_facility = 1}}}。常见坑：1.省级建筑与州级建筑混淆：本 effect 只能放置省级设施（如 land_facility、air_base 等省级字段），若误填州级建筑字段（如 industrial_complex），效果将不生效且通常不报错，新手容易长时间排查不出原因，2.忽略双层 scope 嵌套：必须同时满足"国家 scope 在外、州 scope 在内"的结构，若直接在州 scope 下调用而省略外层国家 scope，游戏无法正确解析目标，导致效果无声失败。scope:STATE，target:none。
set_state_province_controller = 设置属于该州且满足条件的省份的控制权（不生成UI提示）。set_state_province_controller常用于事件或决议触发后，将某个州内部分省份的控制权转交给指定国家，而无需改变整州控制权，适合处理内战分裂、占领线重置或特殊战役脚本。与 set_state_controller_to 相比，它的优势在于可通过 limit 块对每个省份的旧控制者进行条件过滤，实现精细化控制。列如：# 在某州 scope 下：将该州内所有由 GER 控制的省份移交给ITA set_state_province_controller = {controller = ITAlimit = {is_controlled_by = GER}}。常见坑：1.忽略 limit 为空的后果：若 limit 块留空，脚本依然合法执行，但会将该州所有省份的控制权无条件转移，容易误操作影响本不该变动的省份，建议始终在 limit 中填写明确的 is_controlled_by 或其他条件，2.混淆省级控制与州级所有权：该 effect 只改变省份的 controller（控制者），不会修改州的 owner（所有者），新手常误以为执行后目标国家就"占领"了该州，实际上所有权仍属原国家，若需同步转移所有权须额外调用 set_state_owner_to。scope:STATE，target:any。
strategic_province_location = 使用州作用域，为省份添加战略位置。strategic_province_location常用于动态战略地图mod中，当玩家完成特定事件或决策后，向某个州添加新的战略位置标记，从而改变AI或玩家的战略规划重心。例如，在一个修改战略轰炸系统的mod里，可以通过事件触发为某个工业州动态注册多个关键省份的战略意义：# 在州 scope 的 option 块中strategic_province_location = {industrial_hub_zone = 3258 rail_junction_zone  = 1204}。常见坑：1.省份 ID 填写错误：省份 ID 必须属于当前 STATE scope 所对应的州，若填入其他州的省份 ID，游戏不会报错但战略位置将无法正确注册，排查时极难发现，2.与 strategic_state_location（白名单中的同类 effect）混淆：两者名称高度相似，strategic_province_location 以单个省份 ID 为粒度指定位置，若误用另一个命令可能导致作用层级不符而产生非预期行为。scope:STATE，target:none。
strategic_state_location = 为当前作用域的州添加战略位置。strategic_state_location常用于mod中动态创建或扩展战略区域，例如在新增自定义地区划分、调整战役地图逻辑时，将特定省份归入某个战略地点分类。典型场景是在游戏开始事件或决议执行后，将新占领的省份动态指定到自定义战略区域，从而影响 AI 的战略规划与资源调度。列如：# 在某个国家事件的 immediate 块中触发，作用于目标州12 = {  # STATE scope strategic_state_location = { my_custom_area = 1234  # 将省份 1234 添加为该战略区域的锚点 }}。常见坑：1.省份 ID 必须实际属于该州：如果填写的 province_id 不归属于当前 scope 的州，游戏会静默忽略或报错，新手常因复制其他州的脚本而未替换省份 ID 导致效果失效，2.战略区域键名须在 strategic_locations 中预先声明：my_strategic_area 这类键名不是任意字符串，必须先在对应的 strategic_locations 定义文件中注册，否则加载时会报未定义错误，mod 效果完全不生效。scope:STATE，target:none。
八、 外交、阵营与战争
create_wargoal = { } = 制造战争借口。create_wargoal常用于事件或决策驱动的剧本mod中，让某国在特定条件触发后自动获得对目标国的战争目标，而无需玩家手动通过外交界面申请。列如：create_wargoal = {type = annex_everything target = FRA}。常见坑：1.漏写 target 字段：create_wargoal 必须在块内明确指定 target（即战争目标的对象国），不少新手误以为"scope 是谁就打谁"而省略该字段，导致脚本报错或效果不生效，2.在错误 scope 下调用：该 effect 只在 COUNTRY scope 下有效，若在 STATE 或 CHARACTER scope 内直接调用（忘记用 owner 等转换），战争目标将无法正常创建且不会有任何错误提示，排查时极易忽略。scope:COUNTRY，target:none。
declare_war_on = { } = 宣战。declare_war_on常用于事件链或焦点树中触发脚本控制的战争，例如在某个国家完成特定国策后强制对目标宣战，绕过正常的战争理由流程。它也适合在AI行为脚本或隐藏事件中控制AI国家之间的战争爆发时机，实现剧情驱动的战争节点。列如：declare_war_on = {target = POL type = annex_everything   # 战争目标类型，需配合 create_wargoal 或直接指定 }。scope:COUNTRY，target:none。
remove_wargoal = { } = 移除战争借口。remove_wargoal常用于外交事件链中，当两国谈判成功或签订协议后，撤销之前通过create_wargoal施加的战争目标，避免战争仍因残留目标而持续。例如在一个"和平谈判"事件选项里，玩家接受条件后移除对目标国的领土主张战争目标：option = {name = peace_negotiation.opt_accept remove_wargoal = {type = take_state target = FRA}add_political_power = -50}。常见坑：1.type 与实际战争目标类型不匹配：若当前对目标国挂载的战争目标类型并非填写的 type（例如实际是 puppet 而写了 take_state），指令会静默失败，战争目标不会被移除，且游戏通常不会报错提示，务必确保类型与 create_wargoal 时一致，2.在没有战争目标存在时调用：对一个当前并无该类型战争目标的国家执行此命令不会崩溃，但也没有实际效果；新手容易误以为命令已生效，建议搭配 [has_annex_war_goal](/wiki/trigger/has_annex_war_goal) 等触发器做前置判断，或通过日志确认状态。scope:COUNTRY，target:none。
战争借口:puppet_wargoal_focus = 傀儡、annex_everything = 吞并、take_state_focus = 征服(策略)、take_state = 征服、take_claimed_state = 割让领土
annex_country = { target = 要吞并的国家代码 transfer_troops = 是否吞并军队 yes/no }。常见坑：1.未判断目标国是否存在：直接写 annex_country = { target = TAG } 而不先用 [exists](/wiki/trigger/exists) 检查，若目标国已被他人吞并则会报错或产生未定义行为，应在触发条件或 if 块中先确认 exists = TAG，2.scope 指向错误：annex_country 的执行主体必须是 COUNTRY scope，若写在 STATE scope 的效果块中会静默失败，新手常因嵌套 scope 层级混乱（如在 every_owned_state 内直接调用）而导致效果不生效，需先用 OWNER 或显式 country = 切回国家 scope。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_to_faction = 邀请加入阵营。add_to_faction常用于构建自定义阵营脚本中，当玩家或AI满足特定条件后自动拉入盟友，例如实现历史事件中某国加入轴心国或盟军的剧本。列如：GER = {add_to_faction = HUN}。常见坑：阵营宿主混淆：add_to_faction的scope必须是阵营创建者（领袖国），而非被拉入的国家；新手常误将scope写成目标国，导致效果无法生效或写成 target = 领袖国的反向写法。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
remove_from_faction = 移出阵营。remove_from_faction常用于事件驱动的外交剧本中，例如让某国因不满盟主而脱离阵营，或在内战/傀儡独立剧情里把新生国家踢出原有派系。下面的例子演示一个选项让TAG国自行退出所属阵营：country_event = {id = my_mod.1 title = my_mod.1.t desc  = my_mod.1.d option = {name = my_mod.1.a # 当前 scope 即为要退出阵营的国家 remove_from_faction = THIS}}。常见坑：1.Scope 指向错误：remove_from_faction 必须在被移除国家的 scope 下执行，而不是在阵营盟主的 scope 下。新手常把它写在盟主 scope 里，导致命令静默失效或移除了错误的国家，2.目标国根本不在任何阵营：若目标国当前并不属于任何派系，执行此 effect 不会报错但毫无效果；建议提前用 [has_country_flag](/wiki/trigger/has_country_flag) 或配合其他外交条件（如检查是否存在阵营成员关系）做好前置判断，避免逻辑漏洞。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
create_faction = 创建阵营。create_faction常用于自定义国家路线的mod中，在特定国策或事件触发时让某国建立专属阵营，例如让某个原本历史上没有阵营的国家在特定条件下拉起自己的势力圈。由于官方已将其标记为deprecated，建议仅在不启用DeeperFactionsDLC的轻量mod中使用，否则应改用create_faction_from_template。列如：completion_reward = {create_faction = NEW_ALLIANCE_NAME}。scope:COUNTRY，target:none。
create_faction_from_template = 创建阵营，内有template、name。当mod需要根据玩家或AI的某个决策、国策路线来动态组建一个带有自定义外观的势力集团时，create_faction_from_template非常适用——它可以在运行时覆盖模板预设的名称、图标和颜色，从而让同一模板在不同剧情分支下呈现不同面貌。例如在一条"联合轴心"的国策里，根据玩家选择的意识形态分支，赋予阵营截然不同的本地化名称和配色：GER = {create_faction_from_template = {template = axis_template name = FACTION_EURASIAN_AXIS icon = GFX_faction_eurasian_iconcolor = { 0.8 0.2 0.1 }}}。常见坑：1.模板 ID 必须提前在 common/faction_templates/ 中定义，直接在 effect 里填写一个不存在的 template 值不会产生报错提示，但阵营将静默创建失败，新手常因此误以为是触发条件写错而反复排查逻辑，2.创建者 scope 必须是该阵营的实际领袖国，若在非领袖国的 scope 下调用，游戏不会自动转移领袖权，可能导致阵营领袖与模板预期不符，进而引发后续 add_to_faction 或外交 AI 的异常行为。scope:COUNTRY，target:none。
is_ally_with = 检查盟友关系。is_ally_with 常用于外交事件或决策的 available/trigger 块中，判断当前国家与目标国是否处于盟友关系，从而限制特定选项仅对盟友开放，例如军事援助决策或联合行动事件。该 trigger 会同时识别同一阵营成员、主从关系(宗主/附庸)以及国家相同的情况，覆盖范围比单纯检查阵营成员更广。列如：# 决策：仅对盟友意大利开放的联合军事演习available = {is_ally_with = ITA has_war = no}。常见坑：1.误以为只检查同一阵营：新手常认为 is_ally_with 等同于"同一阵营成员"检查，但它同样对宗主-附庸关系返回真，若场景中需要严格区分"阵营盟友"与"主从关系"，需额外用其他条件排除附庸情况。2.在非 COUNTRY scope 下使用：该 trigger 仅支持 COUNTRY scope，若误用于 STATE 或 UNIT LEADER 等 scope 内会导致脚本报错或静默失效，需确保外层作用域是国家级别。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_opinion_modifier = { } = 添加外交好感修正。add_opinion_modifier常用于外交事件、国策完成或决策触发后，向特定国家添加好感度/厌恶度修正，例如在盟约签订事件中提升双方好感，或在宣战后向受害国施加负面舆论。它需要预先在opinion_modifiers文件中定义好修正器，脚本中直接引用该修正器名称即可。列如：GER = {add_opinion_modifier = {target = ITA modifier = treaty_signed_positive}。常见坑：忽略双向性：add_opinion_modifier只对target方添加修正，即只改变当前scope国家"对 target"的看法，若需要双方互相产生好感，必须在双方各自的scope下分别调用一次，漏写另一侧会导致外交关系单方面生效。scope:COUNTRY，target:any。
reverse_add_opinion_modifier = 暂时不知道。reverse_add_opinion_modifier用于让目标国对当前scope国产生好感/恶感，典型场景是当玩家国发出援助或索取利益时，让受援方/受损方对自己产生反馈性态度，而无需切换到对方scope再写add_opinion_modifier。例如：every_faction_member = {reverse_add_opinion_modifier = {target = ROOT modifier = grateful_for_aid}}。常见坑：1.方向搞反：新手常把 reverse_add_opinion_modifier 和 add_opinion_modifier 的主客体混淆——前者是目标对我产生看法，后者是我对目标产生看法，写在同一 scope 下时效果完全相反，务必用注释标注清楚再对照检查，2.modifier 未在 opinion_modifiers 文件中定义：本 effect 引用的 modifier 键名必须在 common/opinion_modifiers/ 中事先声明，若拼写错误或文件缺失，游戏不会报明显错误但意见修正将静默失效，调试时容易遗漏。scope:COUNTRY，target:any。
add_relation_modifier = 添加关系修正。add_relation_modifier常用于外交系统mod中，为两个特定国家之间附加持久性静态修正，例如签订秘密协议后赋予双方额外贸易收益或外交压力加成。与普通add_opinion_modifier不同，它绑定的是static modifier，可以携带更丰富的数值效果。列如：GER = {add_relation_modifier = {target = ITA modifier = secret_pact_bonus}}。常见坑：1.modifier 必须在 static_modifiers 中预先定义：新手常直接填写一个未在 common/modifiers/ 中声明的名称，导致修正静默失效且不报错，实际游戏内毫无效果，2.target 填写方向易搞反：该 effect 是在当前 scope 国家身上执行，target 指向对方，修正是附加在"当前国 → target 国"这条关系上，而非双向生效；若需双向，必须在双方 scope 下各执行一次。scope:COUNTRY，target:THIS。
remove_relation_modifier = 移除关系修正。remove_relation_modifier常用于外交事件或焦点树完成后撤销之前通过add_relation_modifier施加的双边关系加成/惩罚，例如停战协议到期、盟约解除或特定剧情阶段结束时清除临时外交状态。典型场景是在一段互惠贸易协议结束后，从当前国家视角移除对目标国的关系修正。列如：# 外交协议到期事件中移除双边修正 country_event = {id = my_mod.42 option = {name = my_mod.42.a # 从本国移除对 ENG 的关系修正 remove_relation_modifier = {target = ENG modifier = trade_pact_bonus }# 同时让 ENG 也移除对我方的修正 ENG = {remove_relation_modifier = {target = ROOT modifier = trade_pact_bonus}}}}。常见坑：1.必须双向手动移除：remove_relation_modifier 只移除"当前 scope → target"方向的修正，若当初用 add_relation_modifier 在双方各自加了一次，则必须分别进入两个 scope 各调用一次移除，否则另一方的修正会永久残留，2.modifier 名拼写必须与添加时完全一致：若 modifier = 的值与 add_relation_modifier 时使用的静态修正名称不匹配（哪怕大小写差异），游戏不会报错但也不会实际移除任何东西，导致修正"消不掉"的难以排查问题。scope:COUNTRY，target:THIS。
give_guarantee = 给予保证。give_guarantee常用于外交剧本事件、国策完成效果或战后和平谈判脚本中，让一国自动对另一国建立保证关系，模拟大国庇护或盟约义务。例如在国策完成后让玩家国家保证一个小国独立：focus = {id = guarantee_small_ally ... completion_reward = { # 当前 scope 为执行该国策的国家 GER = { # 切换到目标国的 scopegive_guarantee = ROOT   # 由 GER 保证触发该国策的国家 }# 或者反向：让 ROOT 保证 GER # ROOT 的 scope 内： give_guarantee = GER}}。注意 执行者 scope 就是发出保证的一方，目标才是被保证国，写之前务必确认当前 scope 是哪个国家。常见坑：1.scope 写反导致保证方向颠倒：give_guarantee 的执行者（当前 scope）是发出保证的国家，目标参数才是被保证的国家。新手常把两国 scope 搞反，结果让小国去"保证"大国，不仅逻辑荒谬，在游戏里也几乎不产生任何实际效果，2.对已不存在或已被吞并的国家执行：若目标国家在脚本执行时已经不存在（exists = no），give_guarantee 会静默失败但不报错，导致剧本推进却看不到任何保证关系出现。建议在执行前加 [exists](/wiki/trigger/exists) 检查，确保目标国仍在地图上。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
white_peace = 白和平。white_peace常用于事件驱动的和平谈判场景，例如当玩家接受某一外交选项时自动结束与特定国家的战争，或在焦点树中触发历史性停战协议。需要注意 ROOT 被视为胜利方，这会影响和平条约名称及相关 on-action 的触发逻辑，因此发起 scope 的选择至关重要。列如：# 芬兰接受停战协议事件country_event = {id = winter_war.5 option = {name = "接受和平条款" # 在 SOV scope 下调用，SOV 为胜利方，FIN 为失败方 SOV = {white_peace = {tag = FIN message = FIN_agree_peace}}}}。常见坑：1.scope 方向写反导致胜负颠倒：white_peace 以 ROOT（即当前 scope 所在国家）为胜利方，新手常误将失败方设为外层 scope，结果和平条约名称、PC on-action 全部反向触发，应仔细确认 SOV = { white_peace = { tag = FIN } } 中 SOV 才是胜者，2.未判断战争是否存在就直接调用：如果两国当前并不处于交战状态，white_peace 不会执行且可能产生静默错误，建议在外层配合 [has_defensive_war_with](/wiki/trigger/has_defensive_war_with) 或类似战争状态检测进行条件保护。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
send_embargo = 发送禁运。
set_truce = { } = 设置停战。set_truce常用于外交事件结算后强制双方进入停火状态，例如和平谈判event结束时阻止玩家向AI立即再次宣战，或在内战结束脚本中为分裂双方设置冷静期。以下示例在德国接受停战协议后，对法国设置90天休战：country_event = {id = my_mod.1 option = {name = my_mod.1.a set_truce = {target = FRA days = 90}}}。常见坑：1.Scope 混淆：set_truce 必须在 COUNTRY scope 下执行，target 填写的是对方国家 tag；新手容易在 STATE scope 的事件块中直接调用，导致脚本报错或静默失效，需确认执行上下文确实是国家 scope，2.双向生效误解：该 effect 会在双方之间同时建立休战，但脚本只需在一方国家 scope 中调用一次，若在双方各自的 option 里分别调用则会重复设置（天数以最后一次为准或产生异常），注意不要重复执行。scope:COUNTRY，target:none。
add_to_war = { } = 强制加入战争。add_to_war 常用于事件驱动的外交场景，例如某国在特定条件下被迫或主动加入盟友正在进行的战争，从而实现"拉入参战"的叙事效果。典型案例包括：历史线中苏联被迫对日宣战、小国在大国施压下加入某一阵营，或玩家 mod 中自定义战争联盟的扩展逻辑。列如：# 英国事件：苏联请求我方加入对波斯的战争 country_event = {id = my_mod.42 option = {name = my_mod.42.a # 英国加入苏联一侧，对波斯宣战 ENG = {add_to_war = {targeted_alliance = SOV enemy = PER hostility_reason = asked_to_join single_target_only = yes}}}}。常见坑：1.targeted_alliance 指向的国家必须已经在战争中，否则游戏会静默报错或直接忽略该指令。新手常犯的错误是在同一事件里先用 add_to_war 再用 declare_war_on 开战，导致执行顺序颠倒、targeted_alliance 尚未入战时指令无效。应先确保盟方已参战（用 [has_defensive_war_with](/wiki/trigger/has_defensive_war_with) 或类似触发器把关），再执行 add_to_war，2.single_target_only 遗漏会导致意外的连锁宣战：若不填或设为 no，加入方将自动对 targeted_alliance 的所有现有敌人宣战，而非只针对 enemy 字段所指定的单一国家，容易在多战线 mod 中造成不可控的外交连锁反应。scope:COUNTRY，target:none。
diplomatic_relation = { } = 建立外交关系。
any_neighbor_country = { } = 任意邻国判断。也可结合tooltip参数为玩家提供更清晰的UI提示。常见坑：1.误用scope：any_neighbor_country只能在COUNTRY scope下使用。若在STATE或PROVINCE scope内直接调用，脚本会静默失败或报错，需先通过OWNER/CONTROLLER等跳转回国家scope再使用，2.混淆"邻国"定义：该 trigger 判断的是陆地或短海峡相连的邻国，并非所有有外交关系的国家。若目标国与本国仅隔大洋相望，不会被计入邻国，切勿用它替代对远距离国家的检查。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
every_neighbor_country = { } = 逐一检查邻国。常见坑：1.忘记写 limit 导致效果作用范围过宽：every_neighbor_country 默认对所有邻国生效，如果不加 limit 过滤，可能意外影响友好国家或盟友，务必在 limit 块中明确约束目标国家的状态。2.误以为 scope 可以是 STATE：该 effect 只在 COUNTRY scope 下有效，如果在某个 state 事件或 every_owned_state 的子块内直接使用，会因 scope 不匹配导致脚本静默失效或报错，需先切回 country scope（如用 owner = { every_neighbor_country = { ... } }）。scope:COUNTRY，target:none。
all_neighbor_country = { } = 所有邻国判断。也可以结合tooltip键来覆盖默认提示文本。常见坑：1.误用 any_neighbor_country 语义：新手容易将"所有邻国"与"任意邻国"混淆，在需要"至少一个邻国满足"时误写了 all_neighbor_country，导致条件几乎永远无法成立（尤其是大国邻国众多时），2.忘记 scope 限制：all_neighbor_country 只能在 COUNTRY scope 下使用；若在 STATE 或 PROVINCE scope 的 limit 块中直接调用，脚本会静默失效或报错，需先用 OWNER 等关键字切换回 COUNTRY scope 再调用。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
is_neighbor_of = 检查接壤状态。常见坑：以控制领土而非主权领土判断：该trigger检测的是"实际控制区域"是否接壤，而非该国"拥有"的核心州或主权州。如果目标国领土被第三方占领导致控制区不再与你相邻，条件会意外返回假，需注意占领状态对判断结果的影响。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_country = { } = 任意国家判断。常见坑：1.把 any_country 当 effect 用：any_country 是纯条件判断，不能放在 effect 块中对所有符合条件的国家执行操作；若想对多个国家执行 effect，应改用 every_country（注意：every_country 不在本页 effect 白名单内，实际使用前请确认你的游戏版本支持），或在 effect 内通过具体 tag 逐一操作。2.忘记嵌套作用域：any_country 内部的 trigger 以被迭代的那个国家为 scope，而非外层的 ROOT 或 THIS；新手常错误地在内部写针对外层国家的条件（如想判断 ROOT 的状态却直接写，实际判断的是被枚举的国家），需要用 ROOT 显式引用外层国家。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_country_division = 暂时不知道。any_country_division 常用于检查某国是否拥有满足特定条件的师团，例如判断敌国是否部署了装甲师、某师团是否超过特定强度阈值，或验证 AI 是否已组建目标模板的部队。典型场景包括事件触发条件、决策的 available 块，以及 focus 的 available 检查。列如：# 检查德国是否有任何师团的组织度低于 30 GER = {any_country_division = {unit_organization < 30 }} # 在 focus available 中：检查本国是否存在任何满编装甲师团 focus = {available = {any_country_division = {division_has_majority_template = {template = "Light Armor Division"}}}}。常见坑：1.作用域写错层级：any_country_division 只能在 COUNTRY scope 下使用，若当前 scope 已经是 STATE 或 DIVISION 则会报错或静默失败。新手常在 any_state 等地理 scope 内直接调用，应先用 OWNER/CONTROLLER 等关键字切回国家 scope 再调用，2.混淆 any_country_division 与 any_state 内的师团迭代：any_country_division 遍历的是该国所有师团，不区分所在州省；若只想检查特定州内的部队，需搭配内层的位置条件过滤，而不是替换成 any_state——两者不等价，直接替换会改变遍历范围和 scope 类型。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_country_of = 暂时不知道。any_country_of 常用于北欧联盟、轴心/同盟国专属事件等需要对一组特定国家做整体判断的场景，例如检查某个阵营内是否有任何一方正在进行防御战，从而触发援助决议。与 any_allied_country 不同，它允许开发者精确指定一个硬编码国家列表或脚本常量，不依赖运行时阵营状态。列如：# 如果苏联、美国或英国中有任何一国已经宣战，则可用available = {any_country_of = {target = { SOV USA ENG }has_offensive_war = yes}}。常见坑：1.target 必须是花括号列表或 constant: 引用，不能直接写单个标签。新手常写成 target = GER 而不是 target = { GER }，导致脚本解析报错或静默失败，2.内部的条件块针对的是 target 列表里的每个国家 scope，而非当前 scope。新手常误以为内部的 trigger 仍在原来的国家 scope 下执行，结果把本国的条件写进去，实际上会在每个目标国身上逐一求值，逻辑完全不同。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_country_with_core = 暂时不知道。any_country_with_core 常用于判断某个州被多个国家声索时是否满足特定条件，例如检查争议领土的所有声索国中是否有任何一方处于战争状态，或用于释放傀儡/转让领土前的前置判断。典型场景包括：在事件或决策中，仅当争议州的所有核心国之一已完成某项科技或具备某个 idea 时才触发。列如：# 在某个 STATE scope 下：检查该州是否有任何核心国正在参与战争 focus = {id = example_focus available = {# 当前 scope 为 STATE（通过 every_owned_state 等进入） any_country_with_core = {has_war = yes}}} # 或在 limit 块中使用，筛选出"至少有一个核心国存在且为主要国家"的州 every_owned_state = {limit = {any_country_with_core = {is_major = yes}}add_resource = {type = steel amount = 2}}。常见坑：1.Scope 混淆：any_country_with_core 必须在 STATE scope 下调用，直接写在 COUNTRY scope 的 trigger 块里会报错或静默失效。进入 STATE scope 通常需要先通过 any_owned_state、every_owned_state 等命令，初学者容易忘记切换 scope 而直接使用，2.把它当 COUNTRY scope 的 any_country 使用：该 trigger 只遍历"对当前州拥有 core"的国家，而不是所有国家；若需要检查全体国家则应换用其他遍历方式，混淆两者会导致条件覆盖范围远小于预期。scope:STATE，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_country_with_original_tag = 暂时不知道。any_country_with_original_tag 常用于历史性事件或决议中，判断"某个历史标签对应的继承国/分裂国是否满足条件"，例如检测奥匈帝国分裂后所有继承者是否仍在交战，或确认英国的所有殖民形态是否都已独立。典型场景是多标签共存时（如 GER 被占领后产生的傀儡政权）统一检查其状态。列如：# 判断是否有任何以法国为原始标签的国家正处于战争中 any_country_with_original_tag = {original_tag_to_check = FRA has_war = yes}。常见坑：1.original_tag_to_check 填写的是被检查目标的原始标签，而非当前 scope 的标签——新手常把当前 scope 国家的标签填入，导致逻辑反向，实际上此字段指定的是"要遍历哪个历史标签对应的所有国家"，2.该 trigger 遍历的是所有当前存在且原始标签匹配的国家，只要有一个满足内部条件即返回真——若想要"所有"此类国家均满足条件，应改用 all_country_with_original_tag（若存在），或通过逻辑取反组合 NOT 来实现全称判断，切勿将 any 语义误当 all 使用。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_country_with_original_tag_of = 暂时不知道。any_country_with_original_tag_of 常用于检查某一文化圈或地缘集团内的任意成员是否满足特定条件，例如在北欧或巴尔干专题 mod 中判断"是否有任意一个原始标签属于某集团的国家正处于战争"，从而触发外交事件或解锁决议。它的 target 支持标签列表或脚本常量，让批量检查无需堆砌多条 OR 分支。列如：# 若任意一个原标签属于南斯拉夫各继承国的国家存在且拥有防御战争，则该决议可用 available = {any_country_with_original_tag_of = {target = { YUG SER CRO SLO } exists = yes has_defensive_war = yes}}。常见坑：1.遗漏 exists 检查：any_country_with_original_tag_of 会迭代所有历史上出现过对应原始标签的国家，若某国尚未被释放或已被吞并，脚本仍可能尝试对其求值并产生意外结果。建议在内层条件首行加上 exists = yes 以排除不存在的国家，2.误用标签列表与常量混写：target 字段只能是单一的标签花括号列表 或 单一的 constant:… 引用，不可同时写两个 target 块或将常量和裸标签混在同一花括号内；后者会导致脚本解析失败且不报明确错误，排查困难。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
every_country = { } = 逐一检查所有国家。every_country 常用于事件或国策效果中，对所有满足条件的国家批量执行操作，例如在一个阵营解散时让所有成员国都失去某个 idea，或者在全球事件触发时给多个国家同步施加战争支持度变化。列如：对所有处于战争且不是玩家国的国家添加一个威胁值every_country = {limit = {has_war = yes is_ai = yes has_war_support > 0.5}add_named_threat = {threat = 1 name = global_war_escalation}add_war_support = -0.05}。常见坑：1.忘记 limit 导致效果作用于所有存在的国家：不加 limit 时 every_country 会遍历游戏中全部国家（包括已亡国但存在 tag 的国家），性能开销大且容易产生意外副作用，建议始终用 limit = { exists = yes } 作为最基础的过滤，2.误以为 scope 自动切换：every_country 内部 scope 已经是被迭代的那个国家，直接写子效果即可；新手容易在里面再套 ROOT / THIS 来引用当前国家却搞混指向，需要引用触发国时应明确使用 ROOT = { ... } 包裹相应效果。scope:any，target:none。
every_country_division = 暂时不知道。every_country_division 常用于 mod 中批量修改一国所有师的模板、组织度或指挥官属性，例如在某事件发生后给苏联全国部队降低组织度来模拟大清洗，或对特定条件下的师统一换装新模板。也可搭配 random_select_amount 实现"随机抽取若干师"的特效，如精锐部队演习奖励。列如：SOV = {every_country_division = {limit = {unit_organization > 50}set_unit_organization = 0.5 reseed_division_commander = yes}}。常见坑：1.忘记写 limit 导致误操作全部师：不加 limit 时效果会作用于该国每一支师，包括训练中或预备役师，容易造成意料之外的全军状态重置；应始终用 limit 配合 unit_organization、division_has_majority_template 等触发器缩小范围，2.在非 COUNTRY scope 下调用：every_country_division 只能在国家 scope 内使用，若在 state scope 或 division scope 中误调用会导致脚本静默失效或报错，需确认外层 scope 已正确定位到目标国家。scope:COUNTRY，target:none。
every_country_with_original_tag = 暂时不知道。every_country_with_original_tag 适合在分裂国家或傀儡国场景中，对所有曾拥有某原始 TAG 的国家（如通过内战或自治领释放产生的多个同源国）批量执行效果，例如同时向所有德国继承者添加某个国家理念或改变政治关系。也可在事件中配合 random_select_amount 随机挑选其中若干个进行操作，避免全量触发带来的平衡问题。列如：# 对所有原始 TAG 为 GER 的国家添加战争支持并设置国家flag every_country_with_original_tag = {original_tag_to_check = GER limit = {exists = yes has_war = yes}add_war_support = 0.10 set_country_flag = received_ger_war_bonus}。常见坑：1.遗漏 original_tag_to_check 字段：该字段是必填核心参数，若省略则 effect 无法正确筛选目标国家，通常会导致脚本静默失效或报错，新手容易将其误认为可选的 limit 条件而放入 limit 块中写成 original_tag = XXX——但 limit 内的 original_tag trigger 与外部 original_tag_to_check 参数作用层不同，不可替代，2.对已亡国 scope 执行效果：如果不在 limit 中加 exists = yes，游戏会尝试对不存在的国家执行子效果，轻则 tooltip 显示异常，重则引发存档错误，务必养成加存在性检查的习惯。scope:COUNTRY，target:none。
random_country = { } = 随机选取国家。random_country 常用于事件或决议效果中，需要对一个满足条件的随机国家执行操作，例如在战争爆发时随机挑选一个中立小国施加威胁值，或随机选一个敌对国家发出外交警告。它与 every_country 的区别在于只作用于其中一个随机目标，适合"抽签式"效果。列如：某事件触发后，随机选择一个存在且非主要国家的国家增加威胁值 country_event = {id = my_mod.1 immediate = {random_country = {limit = {exists = yes is_major = no has_war = no}add_named_threat = {threat = 2 name = my_mod_threat_key}}}}。常见坑：1.忘记写 limit 导致随机池过大：不加任何限制时，random_country 会把所有已定义的国家标签（含未生成的国家）纳入随机池，极易触发对不存在国家执行效果的报错；至少应加 exists = yes 作为最低门槛，2.误以为 scope 会自动切换到被选中国家：random_country 的子块内 scope 已经是被选中的随机国家，若在子块内再用 ROOT / PREV 引用原始国家时需明确写出，否则效果会错误地叠加在随机国家自身上而非预期目标scope:any，target:none。
random_country_division = 暂时不知道。random_country_division 常用于 mod 中对某国的随机一支师进行战斗状态修改，例如在事件触发后随机削弱一支部队的组织度，或为随机一支师更换模板以模拟装备改装。典型场景包括：战争爆发时随机一支师遭受奇袭损失、或通过剧本事件为随机满足条件的师赋予新指挥官。列如：# 某国遭遇突袭，随机一支步兵师损失组织度GER = {random_country_division = {limit = {division_has_majority_template = {template = "Infantry Division"}}set_unit_organization = 0.1}}。常见坑：1.忘记 scope 必须是 COUNTRY：random_country_division 只能在国家 scope 下调用，若写在 state scope 或 division scope 内会被解析器静默忽略或报错，新手常在 every_state 嵌套内误用此命令，2.limit 留空导致逻辑混乱：省略 limit 块时效果会对任意一支师生效（包括预备役或海外驻军），建议始终用 [division_has_majority_template](/wiki/trigger/division_has_majority_template) 或 [unit_strength](/wiki/trigger/unit_strength) 等条件明确缩小范围，避免出现意料之外的师被命中。scope:COUNTRY，target:none。
random_country_with_original_tag = 暂时不知道。random_country_with_original_tag 常用于需要对某个历史国家的"继承者"执行操作的场景，例如内战后出现多个带有相同原始标签的派系国家，或在事件中对"真正的"某国（无论当前标签如何）随机选取一个进行外交/资源操作。典型场景是给所有英国分裂体中随机一个施加效果，而无需硬编码其动态标签。列如：# 事件效果：随机找一个原始标签为ENG的国家，若其正在参战则给予稳定度奖励 random_country_with_original_tag = {original_tag_to_check = ENG limit = {has_war = yes exists = yes}add_stability = 0.05 add_war_support = 0.05}。常见坑：1.遗漏 original_tag_to_check 字段：该字段是本 effect 的核心必填参数，若省略则行为未定义或遍历范围不符合预期，新手容易误以为 limit 中的 original_tag trigger 可以替代它，但两者作用层级不同，original_tag_to_check 是筛选候选池的前置条件，limit 是在候选池上的额外过滤，2.误用 tag 代替 original_tag 做校验：在 limit 内用 tag = ENG 只会匹配当前游戏标签恰好是 ENG 的国家，无法覆盖内战或傀儡产生的同原始标签衍生国，应改用 original_tag = ENG trigger 才能与 original_tag_to_check 的筛选逻辑保持一致。scope:any，target:none。
any_enemy_country = { } = 任意敌国判断。常见坑：1.scope 方向混淆：any_enemy_country 的 scope 是 COUNTRY，内部子块自动切换到被遍历的敌国 scope，若在子块内仍写针对原国家的条件（如检测己方科技），需要用 ROOT 或 PREV 显式引用，否则会错误地检测敌国自身，2.与 all_enemy_country 语义混淆：any_enemy_country 只要有一个敌国满足即返回真，而 all_enemy_country 要求所有敌国都满足才返回真；新手常将两者写反，导致条件过严或过松而行为异常。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_allied_country = { } = 任意盟国判断。常见坑：1.误以为包含自身：any_allied_country 明确不包含当前 scope 的国家本身，若需要同时检查自身条件，须在外层单独添加对应 trigger，不能依赖此命令覆盖自身，2.与阵营成员混淆：该 trigger 检查的是双边同盟关系（is_ally_with 语义），而非阵营（faction）成员关系；阵营内的国家不一定互为盟友，若想遍历阵营成员应改用 all_allied_country 结合 is_in_faction 或直接对阵营逻辑单独处理。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_other_country = { } = 任意其他国家判断。常见坑：1.忘记它排除自身：any_other_country 不包含当前 scope 所在国家本身，若逻辑上需要"包括自身"，不能用此 trigger 替代 any_allied_country 等其他遍历，两者行为不同，混用会导致条件永远无法命中或逻辑错误，2.内层 scope 未收窄导致性能问题：any_other_country 会遍历游戏内所有存在的国家，如果内层条件过于复杂（嵌套多个遍历类 trigger），在大型 mod 中会产生明显性能开销，应尽量用 exists = yes、is_major = yes 等廉价条件前置过滤。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_other_country_of = 暂时不知道。any_other_country_of 常用于联盟/阵营事件中，检查指定国家列表里是否有任意其他国家（排除当前 scope 国）满足特定条件，例如判断北欧诸国中是否有任何一国正处于防御战争。也适合用于脚本常量管理的国家组检测，避免写大量重复的 OR 块。列如：# 当北欧国家组中有任意其他国家（排除自身）处于战争时，本事件选项才可用 country_event = {id = nordic.1 option = {name = nordic.1.a trigger = {any_other_country_of = {target = { SWE NOR FIN DEN }has_war = yes}}add_war_support = 0.05}}。常见坑：1.忘记"排除自身"的含义：该 trigger 会自动排除当前 scope 的国家，因此把自身也加入 target 列表是无效的——自身永远不会被计入判断，不需要额外写 NOT = { tag = ROOT } 来过滤，但若误以为自身也会被检测则会导致逻辑错误，2.target 只接受国家标签列表或 script constant，不能直接写 scope 关键字作为列表内容：例如写成 target = { ALLIES } 是无效的，ALLIES 并非合法国家标签；若需要动态国家集合应使用预先定义好的 constant: 脚本常量，否则条件将静默失败。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
any_other_country_with_original_tag_of = 暂时不知道。常用于"北欧联盟"或"轴心小国"类 mod 中，检测某一标签组内是否有任何其他国家（排除当前 scope 国家）正处于防御战或满足某种条件，从而触发外交事件或决议。例如检测斯堪的纳维亚国家中是否有盟友正在遭受入侵，以决定是否开放互助选项。列如：# 当北欧任何其他国家正在打防御战时，本国才显示"驰援北欧"决议 available = {any_other_country_with_original_tag_of = {target = { SWE NOR FIN DEN ICE }has_defensive_war = yes}is_in_faction = yes}。常见坑：1.混用 any_country_with_original_tag_of 与 any_other_country_with_original_tag_of：前者包含当前 scope 国家本身，后者排除当前国家；若当前国家也在 target 列表中却不应被计入时，忘记使用 other 版本会导致条件永远为真，2.target 写成单个 tag 而非列表：target 字段要求花括号包裹的标签列表（或 constant: 脚本常量），直接写 target = SWE 会导致解析错误，正确形式为 target = { SWE }。scope:any，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
every_other_country = { } = 逐一检查其他国家。常见坑：1.忘记 limit 导致遍历全图：不加 limit 时效果会作用于游戏内所有其他国家（包括尚未生成的释放国），既可能引发意外的游戏状态改变，又会带来严重的性能问题，务必用 limit 缩小范围。2.将 scope 内的 effect 误写为当前 scope 的命令：进入 every_other_country 块后 scope 已切换到被遍历的目标国家，若仍想对原始国家（如 SOV）执行操作，需用 ROOT = { ... } 显式引用，否则命令会错误地作用在被遍历的国家上。scope:COUNTRY，target:none。
random_other_country = 暂时不知道。random_other_country 常用于"随机向一个满足条件的他国发送外交事件"或"对一个随机敌对/中立国执行惩罚/奖励效果"，典型场景包括随机援助、随机宣战目标抽取、以及随机扩散意识形态等。注意它自动排除当前 scope 国家，无需额外过滤。列如：随机向一个与本国没有战争、且是 AI 的小国宣传并增加其战争支持random_other_country = {limit = {is_ai = yes has_war = no is_major = no}add_war_support = 0.05 country_event = { id = my_mod.42 }}。常见坑：1.忘记写 limit 导致选中意外国家：不加 limit 时，游戏会从所有存在的国家（exists = yes 不是默认保证的）中随机抽取，可能抽到已亡国或无意义的傀儡，应在 limit 中至少加 exists = yes 作为基础过滤，2.误以为可以用 random_other_country 获取"随机敌方国"：该效果的范围是所有国家（排除自身），"敌方"需要在 limit 里通过 has_war_with = ROOT 或 any_enemy_country 等 trigger 显式限制，否则选取范围远超预期。scope:any，target:none。
every_subject_country = 逐一检查所有傀儡国。every_subject_country常用于宗主国向所有傀儡国批量施加效果的场景，例如战争结束后统一给附庸国解除战争目标、添加国策树，或在宗主国完成某研究时为所有附庸同步技术加成。下面示例演示苏联对所有附属国批量添加战争支持并标记国家flag：列如：SOV = {every_subject_country = {limit = {has_war = yes}add_war_support = 0.05 set_country_flag = received_soviet_support}}。常见坑：1.忘记作用域已切换：every_subject_country 的子块中作用域已经切换到各个附属国，若需要在子块内引用宗主国自身（如宣战、转移状态），必须显式用 ROOT 或 PREV 来引用，否则会对附属国自身执行错误的操作。2.limit 条件写在错误的作用域层级：limit 块内的触发器已经以附属国为作用域，新手容易误将宗主国的条件（如宗主国的 has_war）直接写入 limit，导致逻辑判断对象错位，应使用 ROOT = { has_war = yes } 这类嵌套方式引用宗主国属性。scope:COUNTRY，target:none。
is_on_continent = 检查所在大洲。常见坑：1.大洲名写错大小写或拼写：合法值为小写英文（如 europe、asia、africa、north_america、south_america、australia），写成 Europe 或 Europa 会静默失败，条件永远不会返回真，且游戏通常不会报错提示。2.在 COUNTRY scope 下直接使用：该 trigger 仅对 STATE scope 有效，若在国家级事件的 trigger 块中直接写 is_on_continent = europe 而不先切换到州 scope（如通过 any_owned_state 等），将导致 scope 不匹配，结果不可预期。scope:STATE，target:none。
has_civil_war = yes/no = 检查是否内战。scope:COUNTRY，target:none。
has_war = 检查战争状态。常见坑：1.忘记指定 scope：has_war 只在 COUNTRY scope 下有效，直接写在 STATE scope 的 limit 块中会报错或静默失效，需要用 OWNER = { has_war = yes } 等方式转换 scope。2.误以为内战不计入战争：内战同样会使 has_war 返回 yes，若想排除内战场景需额外配合 NOT = { has_civil_war = yes } 进行过滤。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_war_with = 检查与指定国家交战。常见坑：1.scope 与目标混淆：has_war_with 的 scope 是 COUNTRY，必须在国家 scope 下调用。新手有时在 state scope 或 unit leader scope 中直接写该 trigger，导致解析错误或静默失效，需要先用 OWNER 等切换到国家 scope。2.双向关系误解：该 trigger 判断的是双方是否处于同一场战争，并非单向宣战方向。因此不需要在双方 scope 下各写一次——只要 A has_war_with B 为真，B has_war_with A 同样为真，重复编写会造成逻辑冗余。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_war_support < 2.0 = 战争支持度大于或小于多少。常见坑：1.比较符号写反：官方示例为 has_war_support < 0.6，新手容易想当然写成 has_war_support = 0.6（精确等于），但战争支持度是浮点数，精确等于几乎永远不会成立，必须使用 < / > 进行范围比较。2.在非 COUNTRY scope 下调用：has_war_support 仅支持国家 scope，若在 owned_state 或 division 等子 scope 内直接书写而不切换回国家 scope，脚本会静默失败或报错，需要用 OWNER / ROOT 等目标显式指回正确 scope。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_war_together_with = 暂时不知道。has_war_together_with 常用于盟友合作相关的国家事件或决策中，例如只有当两国并肩作战时才允许触发联合军事援助决策，或在外交 AI 策略里判断当前是否与目标国处于同一战线。典型场景：某派系成员想对共同敌人发动追加战役，先确认双方确实同在一场战争的同侧再执行后续 effect。列如：# 仅当本国与 GER 在同一场战争中并肩作战时，才允许触发联合进攻决策 available = {has_war_together_with = GER}。常见坑：1.把"同盟"与"同侧参战"混淆：两国同属一个派系或互相有保证并不意味着 has_war_together_with 返回真，只有双方在同一场战争且站在同一阵营才会触发；若目标国尚未 add_to_war，此 trigger 会静默返回假而不报错，极易导致条件永远不满足。2.scope 指向错误：该 trigger 必须在 COUNTRY scope 下使用，若误写在 STATE 或 CHARACTER scope 里游戏不会提示，但逻辑会直接失效；检查时要确认外层 scope 确实是一个国家标签或对应的 scope 块。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_war_with_major = yes/no = 检查是否与主要国家在战争状态。has_war_with_major常用于判断某国是否已陷入大国战争，从而触发特定事件、解锁决议或限制外交行动。常见坑：1.混淆"大国"判定标准：游戏内"major"由引擎根据综合实力动态评定，并非固定国家列表。新手有时以为只有默认七大国才算 major，实际上游戏进程中实力膨胀的国家也可能被升格为 major，导致 trigger 在意料之外的情况下返回 yes。2.忘记指定 = yes 或 = no：该 trigger 必须明确赋值，直接写 has_war_with_major 而不加 = yes 会导致脚本解析报错或静默失效，尤其在嵌套条件块中容易被漏掉。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_wargoal_against = 暂时不知道。has_wargoal_against 常用于判断某国是否已经对目标国家宣告了战争目标，从而控制决策或焦点的可用条件——例如"只有当玩家已对目标国拥有特定战争目标时，才允许触发后续外交事件或强化战争选项"。在多路线 mod 中也常用于互斥判断，防止玩家重复添加相同性质的战争目标。列如：# 只有当本国已对德国持有夺取州省类战争目标时，决策才可用 available = {has_wargoal_against = {target = GER type = take_state}}。常见坑：1.混淆"有战争目标"与"处于交战状态"：has_wargoal_against 只检查是否存在战争目标，即使尚未宣战也会返回真；新手常误以为它等同于"正在与该国交战"，需要额外配合 [has_defensive_war_with](/wiki/trigger/has_defensive_war_with) 或其他交战状态 trigger 才能准确判断。2.target 填写了不支持的 scope 关键字：target 字段只接受白名单内的 scope 指向（如 THIS、ROOT、FROM 等）或具体国家 tag，直接写省份或州省 ID 会导致脚本报错或条件永远不成立，务必确认填入的是合法的国家 scope。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_war_with_wargoal_against = 暂时不知道。has_war_with_wargoal_against 常用于判断当前国家是否对某一特定目标发动了带有特定战争目标的战争，典型场景包括：决策或国策的解锁条件（例如只有当玩家以"吞并国土"为战争目标进攻德国时才能激活某个特殊决策），或者 AI 逻辑中检测战争意图以决定是否触发事件。列如：# 仅当本国以"占领州省"为战争目标对 GER 开战时，该决策才可用available = {has_war_with_wargoal_against = {target = GER type = take_state}}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
surrender_progress > 0.1 投降倾向高于10%
country_exists = 检查国家存在。
has_capitulated = 检查投降状态。
is_subject = 暂时不知道
is_in_faction_with = 检查同阵营状态。
is_in_faction = 检查是否在阵营中。
has_government = 检查政体。
original_tag = 检查原始国家代码。
tag = 检查当前国家代码。
is_ai = 检查是否为AI控制。
exists = 检查国家是否存在。
threat > = 检查全球紧张度。
has_opinion = { } = 检查外交好感度数值。
has_military_access_to = 检查军事通行权。判断当前国家是否拥有指定国家的军事通行权。
has_guaranteed = 检查独立保证。判断当前国家是否对指定国家提供了独立保证。若被保证国遭到攻击，保证国将自动参战。
dismantle_faction = 解散由当前国家领导的阵营。
give_military_access = 给予指定国家军事通行权。
puppet = 将指定国家变为傀儡（默认会取消该傀儡国现有的战争关系）。
start_peace_conference = 在两个交战国之间启动有限的和平会议（仅指定的战败国及其潜在附属国参与）。
transfer_navy = 将当前作用域国家的全部海军舰队转移给目标国家（注意：不支持航空母舰）。
九、 政治、政体与领导人
set_politics = { } = 设置政治体制（含 ruling_party, elections_allowed, parties）。scope:COUNTRY，target:none。
set_party_name = { } = 设置政党名称。set_party_name 常用于政治改革 mod 中，当玩家通过国策或决议改变国家政体时，将对应意识形态的政党名称替换为更符合剧情的称呼（例如将某国的法西斯党重命名为本土化的党派名）。也可用于历史还原 mod，在特定时间节点触发事件后动态更新政党名，使其与历史一致。列如：# 在某国策完成后，将法西斯意识形态政党改为自定义名称focus = {id = rename_party_fascism ... completion_reward = {set_party_name = {ideology = fascism long_name = "国家联合阵线" name = "国联阵线"}}}。常见坑：1.ideology 字段填写错误：必须使用游戏内部意识形态 key（如 fascism、democratic、communism、neutrality），不能填写子意识形态或自造字符串，否则命令静默失效且不会报错，非常难以排查。2.忽略 long_name 与 name 的区别：两者均需填写，name 是简称（用于界面空间有限处），long_name 是全称（用于政党列表等），只填一个会导致另一处显示空白或回退到默认值。scope:COUNTRY，target:none。
create_country_leader = 创造国家领袖(领袖格式去历史文件找)。create_country_leader 最常见于 mod 添加新势力、政治剧变或内战事件中，用于为某国即时生成并指定一位特定意识形态的领袖。例如在一个架空历史 mod 里，当某国通过焦点完成政变后，自动替换掉原领导人：某国完成政变焦点后的 completion_reward GER = {create_country_leader = {name = "Heinrich Müller" desc = "MUELLER_DESC" picture = "Portrait_GER_mueller.dds" expire = "1965.1.1" ideology = fascism_ideology traits = {ruthless_dictator}}}。常见坑：1.意识形态字段填写层级错误：ideology 填的是子意识形态（如 despotism、fascism_ideology），而非父级意识形态分组（如 neutrality、fascism）。新手常把父级名填进去导致领袖无法正确绑定政党，却不报错只是静默失败。2.同名/同 token 角色未被正确复用：官方描述说明若同名角色已存在会直接追加领袖角色，但若 picture 或 desc 字段与已有角色不一致，行为可能不符合预期。最稳妥的做法是：对于已在 characters 块中定义过的角色，改用 add_country_leader_role 而非重复调用此命令。scope:COUNTRY，target:none。
remove_country_leader_trait = 领袖特质 = 移除领袖特质。在历史 mod 或事件链中，当某位领袖因政局变化不再适合某种执政特质时，可用此效果动态调整其属性，例如一国领袖在经历政治改革后移除"独裁者"或"underage_monarch"等特质。若某角色同时拥有多种阵营意识形态的领袖角色（如匈牙利霍尔蒂同时担任多个意识形态的领袖），则必须通过 ideology 字段精确指定目标角色，否则游戏无法判断要移除哪个角色的特质。列如：# 在一个事件 option 中，移除苏联斯大林的某个特质SOV_joseph_stalin = {remove_country_leader_trait = underage_monarch} # 对拥有多意识形态角色的领袖，必须指定 ideology HUN_miklos_horthy = {remove_country_leader_trait = {ideology = oligarchism trait = anti_communist}}。常见坑：1.多意识形态角色忘写 ideology 字段：若角色同时持有多个意识形态的领袖角色，直接写 remove_country_leader_trait = some_trait 不会报错但可能静默失效或行为不确定，必须用 { ideology = ... trait = ... } 的完整写法明确指定。2.在 COUNTRY scope 下误用于非当前执政领袖：以国家 scope 调用时，效果只作用于当前执政领袖，若想对某个尚未执政的备用角色（bench character）移除特质，必须切换到对应的 CHARACTER scope，否则会修改到错误的人物。scope:COUNTRY, CHARACTER，target:none。
ban_ideology = 禁止特定意识形态。
unban_ideology = 解除意识形态禁令。
has_banned_ideology = 检查意识形态禁令。
start_ideology_civil_war = { } = 触发意识形态内战。
add_country_leader_role = { } = 添加领导人角色。在 mod 中常用于为已有角色动态赋予国家领导人身份，例如在某条国策或事件触发后让一名将领或顾问"转型"为国家元首，而无需重新创建整个角色。以下示例在一个国家事件中将某角色提升为领导人并赋予意识形态特质：country_event = {id = my_mod.1 immediate = {add_country_leader_role = {character = "GER_custom_leader" promote_leader = yes country_leader = {ideology = fascism_ideology expire = "1960.1.1.1" traits = {dictator}}}}}。常见坑：1.在 COUNTRY scope 下遗漏 character 字段：只有在 CHARACTER scope 内时该字段才可省略；若在国家事件或国策效果块（COUNTRY scope）中忘写 character = "..." 则指令无效，且游戏通常不会报错，导致难以排查。2.promote_leader = yes 与已有在任领导人冲突：若目标意识形态当前已有活跃领导人，强制 promote_leader = yes 会直接顶替现任者，可能打断玩家正在进行的意识形态路线；建议搭配 [can_be_country_leader](/wiki/trigger/can_be_country_leader) 或先用 [remove_country_leader_role](/wiki/effect/remove_country_leader_role) 清理旧角色再执行。scope:COUNTRY, CHARACTER，target:none。
promote_character = { } = 提拔角色。promote_character 常用于国家焦点或事件中，将某个角色提升为执政党党魁（若该党为执政党则同时成为国家领袖），典型场景如政变事件、意识形态转变后的权力交接、或 DLC 式角色扮演 mod 中的剧情推进。当一个角色同时持有多个意识形态的国家领袖角色时，必须明确指定 ideology 参数，否则游戏无法判断应提升哪个身份。列如：在国家 scope 的事件 option 中，将 Rommel 提升为子意识形态领袖country_event = {id = ger.101 option = {name = ger.101.a promote_character = {character = GER_erwin_rommel ideology = xxx }}}# 在角色自身 scope 中直接提升（无需指定角色名）GER_erwin_rommel = {promote_character = xxx}。常见坑：1.多意识形态角色忘记指定 ideology：若一个角色通过 add_country_leader_role 绑定了多个意识形态，直接写 promote_character = GER_xxx 而不附带 ideology 字段，游戏将报错或行为不确定；务必在这种情况下使用块式写法并明确填写 ideology。2.角色尚未拥有国家领袖角色就执行提升：promote_character 的前提是角色已经具备对应意识形态的国家领袖角色（通过 add_country_leader_role 或在角色定义中声明），若角色只有将领/顾问角色而没有领袖角色，该指令不会有任何效果，也不会报错，极易造成调试困难。scope:COUNTRY, CHARACTER，target:none。
retire_character = 退役/移除角色。retire_character 常用于剧情事件中强制将某个人物"退休"——例如国家领袖被政变推翻、将领阵亡/叛逃等情节，或者 Focus 完成后需要将旧角色清场以替换新角色。在 mod 中尤其适合搭配 create_country_leader / create_corps_commander 等指令，先退休旧角色再生成新角色，实现人事换代。# 某国家焦点完成后，将旧顾问/领袖退休complete_focus_effect = {retire_character = GER_old_advisor_token add_ideas = GER_new_advisor_idea}。常见坑：1.Token 必须属于当前 scope 的国家：retire_character 在 COUNTRY scope 下执行，若角色 Token 属于另一个国家（例如通过事件跨国触发时误用 ROOT/FROM 混淆），角色不会被退休且不会报错，效果静默失败，调试时极难发现。2.退休即永久移除所有职务：该命令会同时解除角色的领袖、顾问、将领等所有身份，若只想移除某一个职务（如仅解除顾问职），应使用 deactivate_advisor 而非 retire_character，否则会误伤该角色在其他职位上的功能。scope:COUNTRY，target:none。
retire_country_leader = 退休国家领导人。retire_country_leader 常用于剧情事件中触发领导人更迭，例如某国领袖因政变、暗杀或任期届满而下野，让党内下一顺位人选自动接任。它也常用于 focus 完成时强制替换现任领导人，以实现政治路线的切换。列如：country_event = {id = my_mod.10 title = my_mod.10.t desc  = my_mod.10.d option = {name = my_mod.10.a # 退休现任领袖，党内下一顺位者接任 retire_country_leader = yes add_political_power = -50}}。常见坑：1.顺位为空导致无人接任：若当前领袖是该党唯一记录的角色，退休后党内顺位为空，国家可能出现无领袖状态或报错；务必提前用 create_country_leader 准备好继任人选，或确认原版已有顺位角色。2.在非 COUNTRY scope 下调用：此 effect 只对国家 scope 有效，若误写在 state、character 等 scope 的执行块内，游戏会静默忽略或抛出错误日志，导致退休逻辑完全不生效，排查时需仔细检查 scope 层级。scope:COUNTRY，target:none。
kill_country_leader = yes = 击杀国家领导人。常用于剧本事件中清除某国的现任领导人，例如政变、暗杀或历史性死亡事件。触发后游戏会自动将该党派的下一位角色提升为新领导人，无需手动指定继任者。典型场景包括让某国在特定时间点完成领导层更迭，或在内战触发前清除旧领导人。列如：country_event = {id = my_mod.1 title = "领导人遇刺" desc = "我们的领导人已经离世。" option = {name = "接受现实" kill_country_leader = yes}}。常见坑：1.误以为可以指定杀死哪位领导人：kill_country_leader 没有任何参数，它只会移除当前执政的国家领袖，无法通过字段指定杀死某个特定角色。若需要针对特定角色，应先切换至该角色的 character scope 使用对应的角色移除指令，而非依赖此 effect。2.忽略继任者为空的情况：如果该党派没有其他候选领导人且未提前用 create_country_leader 准备好继任者，执行后国家可能陷入无领导人状态，导致后续依赖 [has_country_leader](/wiki/trigger/has_country_leader) 的条件判断全部失效，需在设计事件链时提前规划好继任人选。scope:COUNTRY，target:none。
set_cosmetic_tag = 改国家名字和旗帜（如果无本地化则不改名）。set_cosmetic_tag 常用于国家改名、改旗、改国歌等视觉变化场景，例如内战结束后让胜利方切换为特定的 cosmetic tag，或者在走某条国策线后让国家以不同的名称与旗帜示人，而不改变其实际 TAG（不影响条约、外交关系等底层数据）。列如：# 国策完成后，苏联切换为"苏维埃帝国"的外观标签 focus = {id = SOV_soviet_empire ... completion_reward = {set_cosmetic_tag = SOV_EMPIRE}}。常见坑：1.cosmetic tag 必须在 common/cosmetic_tags/ 中预先定义，否则游戏会静默忽略或报错——新手常直接写一个不存在的 tag 名，导致外观没有任何变化却不报任何提示。2.重复调用不会"叠加"，后一次调用会直接覆盖前一次；如果多条事件链都可能修改同一国家的 cosmetic tag，需要用 [has_cosmetic_tag](/wiki/trigger/has_cosmetic_tag) 做好判断，避免意外覆盖掉预期的外观。scope:COUNTRY，target:none。
has_country_leader = { } = 检查特定领导人。has_country_leader 常用于判断某个特定角色是否正在领导国家，从而触发专属剧情、解锁特定决议或限制科技树分支。例如在一个架空 mod 中，只有当某位领袖在位时才允许玩家激活特定的国家精神：available = {has_country_leader = {character = GER_my_custom_leader ruling_only = yes}}。常见坑：1.忽略 ruling_only 的默认值：该字段默认为 yes，若你需要检查角色即使未执政也在国家角色列表中（如担任顾问期间），必须显式写 ruling_only = no，否则条件永远不会为真。2.将此 trigger 用于本地化文本：官方明确标注"Don't localize this"，不要将其放入 custom_trigger_tooltip 对玩家展示，否则 tooltip 会显示无意义的调试文本而非可读信息；应另外用 [has_character](/wiki/trigger/has_character) 等 trigger 配合自定义 tooltip 来代替。scope:COUNTRY，target:none。
has_country_leader_ideology = 暂时不知道。has_country_leader_ideology 常用于区分不同意识形态领袖下的事件选项或决议可用性，例如判断当前执政者是否属于法西斯主义，从而解锁特定的战争借口或国策分支。在多派系内战 mod 中，也常用来在同一国家标签下根据领袖意识形态动态切换可用的决策池。列如：# 仅当国家领袖为法西斯主义时，该决议才可用available = {has_country_leader_ideology = fascism_ideology}。常见坑：1.意识形态写的是 ideology group 而非 sub-ideology：游戏内意识形态分组（如 fascism）与子意识形态（如 nazism）是两层概念，此 trigger 接受的是 sub-ideology 键名，若直接填写分组名将永远返回假，需确认填入的是 _ideology 后缀的具体子意识形态字符串。2.与执政党意识形态混淆：此 trigger 检查的是当前活跃领袖的意识形态，而非国家的执政党意识形态；若领袖角色未被正确激活或已退出执政，判断结果会与预期不符，应同时确认领袖是否处于活跃状态。scope:COUNTRY，target:none。
has_country_leader_with_trait = 暂时不知道。常见于政治事件、顾问系统或国策树中，用于判断当前国家领袖是否持有特定 trait，从而触发不同的剧情分支或限制某些选项。例如在一个专注于领导层更迭的 mod 中，可以检测领袖是否拥有某个负面特性来触发内乱事件。列如：# 事件选项中，仅当领袖拥有 "incompetent" 特性时才可用option = {name = my_event.option_a trigger = {has_country_leader_with_trait = incompetent}add_stability = -0.05}。常见坑：1.trait 名称拼写必须与 leader_traits 定义完全一致，包括大小写和下划线，哪怕只差一个字符也会静默失败（条件永远返回 false），且游戏不会报错，极难排查。2.该 trigger 只检测当前执政领袖，若某角色同时担任将领或顾问，其在那些职位上持有的 trait 不会被这个 trigger 检测到；需要检测军事指挥官特性时应改用针对 unit leader 的相关 trigger。scope:COUNTRY，target:none。
add_country_leader_trait = 添加领导人特质。常用于剧本事件或国策完成后为领导人动态添加特质，例如在玩家完成某条意识形态路线国策后，给当前国家领袖赋予象征其政策风格的特质。当一个角色同时拥有多个领导人角色（如同时担任不同意识形态路线的领袖）时，必须通过 ideology 字段指定目标意识形态，否则脚本将报错或行为不可预期。列如：HUN_miklos_horthy = {add_country_leader_trait = {ideology = oligarchism trait = anti_communist}}。scope:COUNTRY, CHARACTER，target:none。
is_historical_focus_on = 检查历史国策状态。
has_idea = 民族精神 = 要求拥有民族精神
NOT = { has_idea = 民族精神 } = 要求没有民族精神
十、 角色、将领与部队
give_unit_leader_role = { } = 授予将领职位。
add_corps_commander_role = { } = 添加将军、元帅、海军将领的军事顾问职位
create_corps_commander = { 内有 （name带""无需写本地化，不带""则写国家tag_人物名，再本地化）name = "" portrait_path = 立绘名 traits = {}可为空，陆军将领/元帅必须填对应的陆军将领/元帅特质 skill = 1~8 attack_skill = 1~10 defense_skill = 1~10 planning_skill = 1~10 logistics_skill = 1~10 } = 创建将军。scope:COUNTRY，target:none。
create_field_marshal = { 同上 } = 创建元帅。scope:COUNTRY，target:none。
create_navy_leader = { 同上，不同的是特质和技能不一样，attack_skill = 1~10 defense_skill = 1~10 maneuvering_skill = 1~10 coordination_skill = 1~10 } = 创建海军将领。scope:COUNTRY，target:none。
generate_scientist_character = { 内有traits skills } = 创建研究实施科学家，skills为specialization_air = 1~3、specialization_land、specialization_naval、specialization_nuclear，traits可为空。scope:COUNTRY，target:none。
add_scientist_role = 为角色添加科学家职位（角色可来自作用域或输入参数）。
add_scientist_xp = 为作用域内的科学家角色在特定专业领域增加经验值。
create_dynamic_country = 创建动态国家并立即对其执行子效果块（常用于内战或释放新国家）。create_dynamic_country 常用于 mod 中在游戏进行中动态生成一个全新的傀儡国、分裂国或特殊剧情国家，而无需在历史文件中预先定义该标签。例如在内战事件或分裂剧情中，可以基于原有国家（original_tag）复制基础数据，再立即在子块中执行一系列初始化效果（设定首都、给予省份、设置政府等）。列如：# 意大利内战：动态创建北意大利分裂政权 create_dynamic_country = { original_tag = ITA copy_tag = ITA set_capital = 516 # 米兰省 transfer_state = 159 transfer_state = 160 set_politics = {ruling_party = communism elections_allowed = no}save_event_target_as = north_italy_breakaway。常见坑：1.子块效果的 scope 理解错误：新手容易忘记 create_dynamic_country 的花括号子块内，scope 已经自动切换到新创建的动态国家，不需要也不应该在子块内再写 = { } 来切换 scope，直接写效果即可；若误以为仍在原始 scope 下执行，会导致效果错误地作用于触发国而非新国家。2.original_tag 与 copy_tag 混用导致数据污染：original_tag 决定新国家的基础模板（国旗、科技树等历史数据来源），而 copy_tag 会额外复制当前游戏内该国的运行时状态（科技、将领等）；不清楚二者区别而同时乱填，容易使新国家意外继承不该有的军事或经济状态，导致平衡性问题。scope:any，target:any。
generate_character = 生成一个角色。若配合every_country使用，可为每个满足limit条件的国家生成该角色的副本。generate_character最常用于历史/架空mod中批量为多个国家生成共用模板的顾问或将领，例如给一组小国同时生成同一类型但各自独立的军事顾问，避免重复编写大量create_corps_commander或add_advisor_role块。它的核心优势在于通过token_base自动为每个国家生成唯一token，天然避免token冲突。列如：every_country = {limit = {OR = {original_tag = BUL original_tag = HUN original_tag = ROM}}generate_character = {token_base = axis_minor_general_1 advisor = {slot = army_chief allowed = { original_tag = PREV }traits = { army_chief_offensive_2 }}}}。常见坑：1.忘记 token_base 的唯一性规则：generate_character 会以 token_base 作为最终 token，若在同一国家重复触发同一 token_base，第二次生成会静默失败或覆盖，务必配合 [has_character](/wiki/trigger/has_character) 在 limit 中做保护判断，2.直接在国家 scope 外调用：此 effect 必须在 COUNTRY scope 下执行（通常是 every_country 内部），若误放在 STATE 或 UNIT LEADER scope 中会导致脚本报错或角色归属异常，调试时注意检查 scope 层级。scope:COUNTRY，target:any。
recruit_character = 将角色招募/附着到当前作用域的国家（必须在国家作用域下使用）。
release_captured_generals_from = 迫使当前作用域国家释放被指定国家俘虏并关押在指定省份的所有将领。
retire = 使当前作用域内的角色退役（需在角色作用域下使用）。
transfer_ship = 将当前作用域国家的指定舰船转移给目标国家。
add_attack = 增加将领进攻技能。
add_defense = 增加将领防御技能。
add_planning = 增加将领计划技能。
add_logistics = 增加将领后勤技能。
add_unit_leader_trait = 添加将领特质。
remove_unit_leader_trait = 移除将领特质。
remove_unit_leader = 移除将领。
is_general_captured = 检查将领被俘状态。
capture_by = 俘虏将领效果。强制将当前作用域内的将领设为被指定国家俘虏的状态。
has_trait = 检查将领特质。
add_skill_level = 增加技能等级。
set_nationality = 将领转移国籍。将领id{set_nationality = tag}。
has_character_flag = 检查角色标记。
set_character_flag = 设置角色标记。
any_character = 检查任何角色。any_character常用于国家级判断，例如检测某国是否已拥有带特定特质的将领/顾问，或在决议/事件available块中确认至少有一个符合条件的角色存在后才允许触发。典型场景包括：动态顾问系统中判断是否有某意识形态的顾问在职、或成就mod中检测某国存在高技能指挥官。列如：available = {any_character = {has_trait = politically_connected is_advisor = yes}}。常见坑：1.作用域混淆：any_character 只能在 COUNTRY scope 下使用，如果直接写在 UNIT_LEADER（将领）scope 的条件块里会静默失败或报错，新手需确认外层 scope 确实是国家。2.内层条件过宽导致误判：省略区分条件（如 is_advisor、is_unit_leader）时，any_character 会扫描国家所有角色（含未雇用顾问、在野将领），只要其中任意一个满足条件即返回真，容易产生非预期的"总是为真"结果。scope:COUNTRY，target:none。
every_character = 暂不知。every_character常用于mod中批量处理某国所有角色的状态，例如在国策或事件中统一给满足条件的将领加trait、清除flag或调整技能。典型场景包括：游戏开始时给所有女性角色批量标记flag，或在某一历史事件触发后给所有陆军指挥官移除特定特质。列如：GER = {every_character = {limit = {is_army_leader = yes has_trait = brilliant_strategist}add_trait = { token = politically_connected } set_character_flag = purge_processed}}。常见坑：1.忘记加 limit 导致误操作全体角色：every_character 默认作用于该国所有角色（包括顾问、情报人员等），不加 limit 筛选会意外改动不相关角色的数据，务必用 is_unit_leader、is_operative 等 trigger 缩小范围。2.在非 COUNTRY scope 下调用：该 effect 仅在国家 scope 中有效，若在 CHARACTER 或 STATE scope 下直接写 every_character 会静默失效或报错，需先通过 ROOT/FROM 等回到正确的国家 scope。scope:COUNTRY，target:none。
every_possible_country = 暂不知
is_general_captured = 检查将领被俘状态。
capture_by = 俘虏将领效果。
create_unit = { } = 创建武装部队（含 division, owner, count）。create_unit 常用于剧情事件、国策完成后为某国生成历史感部队，例如在国策链末尾为玩家凭空生成一支精锐师，或在事件触发时为 AI 国家增援前线。配合 prioritize_location 可将部队尽量投放到指定省份，适合演绎特定战役的开局局面。列如：# 国策完成后为满洲国生成一支精锐步兵师MAN = { create_unit = { division = "name = \"关东守备第一师\" division_template = \"Infantry Division\" start_experience_factor = 0.3" owner = MAN prioritize_location = 12406 allow_spawning_on_enemy_provs = no count = 1 divisional_commander_xp = 2}}。allow_spawning_on_enemy_provs = 允许敌占区生成。prioritize_location = 优先生成位置。常见坑：1.division 字段的模板名必须与目标国家已有的师团模板完全一致（大小写、空格均不能有误），否则游戏会静默失败——不报错但部队根本不会生成，新手常因此以为脚本没执行。2.忘记指定 owner 或 owner 所指国家当前不存在，会导致部队归属混乱或直接报错；在动态国家脚本中应先用 [country_exists](/wiki/trigger/country_exists) 确认国家存在，再执行创建。scope:any，target:none。
division_template = { } = 编制模板定义根节点。division_template常用于国家焦点、决策或历史开局事件中，为某国动态添加自定义师团模板，例如在专属国策完成时解锁某种精锐师型。常见坑：1.模板名称重复不报错但会覆盖：若已存在同名模板，游戏不会报错提示，而是静默覆盖原有模板，导致玩家已有的该名称师团编制被意外修改，开发时务必保证模板命名唯一。is_locked = 编制锁定。division_names_group = 编制命名组。regiments = { } = 营级单位定义。support = { } = 支援连定义。scope:COUNTRY，target:none。
add_units_to_division_template = 暂时不知道。add_units_to_division_template 常用于在国家事件或国策完成时动态强化某个师团模板，例如为某国的精英步兵师补充炮兵或工兵支援连，无需玩家手动操作即可完成编制升级。也可用于 AI 脚本中，让特定国家在开局或触发特定条件后自动获得更完整的战斗编制。列如：country_event = {id = my_mod.1 immediate = {add_units_to_division_template = {template_name = "Elite Infantry Division"regiments = {infantry = 0 artillery_brigade = 1}support = {engineer = 0 artillery = 0}}}}。常见坑：1.template_name 必须与游戏内模板名称完全一致（区分大小写和空格），若拼写有误，命令会静默失败而不报错，导致新手长时间找不到原因。2.列索引（x 值）是指目标列槽位，而非兵种的添加数量——例如 infantry = 2 表示将步兵添加到第三列（x=2）的第一个可用槽，而非添加 2 个步兵团，混淆这一点会导致编制结构完全不符合预期。scope:COUNTRY，target:none。
change_division_template = 暂时不知道。change_division_template 常用于剧本事件或决议中，将某国的师级模板名称切换为新模板，例如在科技完成后自动将旧式步兵师升级为摩托化师模板。它也常见于 mod 中为 AI 国家在特定历史节点触发模板更换，以模拟编制改革。列如：country_event = {id = my_mod.1 title = "陆军编制改革" option = {name = "推行新编制"change_division_template = "精锐步兵师"}}。常见坑：1.模板名称大小写与空格必须完全一致：游戏匹配模板时区分大小写和空格，若填写的字符串与实际模板名称哪怕一个字符不同，效果会静默失败且不报错，很难察觉。2.作用对象不明确：该命令影响的是当前 scope 下的师，若 scope 没有正确锁定到目标单位，可能意外更改了非预期的部队模板，建议在测试时开控制台逐条核验效果。scope:(none)，target:none。
clear_division_template_cap = 暂时不知道。当 mod 中需要通过事件或决议动态解除某个师团模板的数量上限限制时，此 effect 非常实用。例如在科技解锁或国策完成后，允许玩家无限制地训练特定精锐模板，可在相应的 option 块中调用它。列如：option = {name = my_event.option_a clear_division_template_cap = {division_template = "Elite Panzer Division"}}。常见坑：1.division_template 字段填写的名称必须与游戏中实际模板名称完全一致（区分大小写和空格），填写错误时游戏不会报错但 effect 静默失败，导致上限并未被清除，新手很难察觉。2.误以为此 effect 作用于 STATE 或 CHARACTER scope，实际上它只能在 COUNTRY scope 下执行，若写在州级或人物事件的 immediate 块中会直接失效，需确认当前 scope 为国家。scope:COUNTRY，target:none。
country_lock_all_division_template = 锁定所有编制模板。常见于剧本事件或决策中，当某国进入特殊历史阶段（如军事管制、战时动员令或外来占领）时，禁止玩家或AI修改师团模板，以保证剧本逻辑的完整性。例如，可在国家焦点完成时锁定所有模板，并附上本地化提示文本让玩家了解锁定原因：country_lock_all_division_template = {is_locked = yes desc = GER_WAR_DISCIPLINE_LOCK_DESC }。常见坑：只锁不解导致永久锁定：该命令会在国家层级加锁，必须再次调用同一命令并将 is_locked 设为 no 才能解锁；新手容易忘记编写对应的解锁逻辑，导致模板在整局游戏中无法修改，且无法通过 set_division_template_lock 单独绕过。scope:COUNTRY，target:none。
create_colonial_division_template = 暂时不知道。此 effect 常用于殖民帝国类 mod 中，让宗主国（如英国 ENG）为其自治领或殖民地（如印度 RAJ）自动创建符合当地风格的师级模板，避免玩家手动在附庸国界面操作。典型场景是在宗主国完成某个国家焦点或决议后，批量为多个殖民地生成统一规格的步兵师模板。列如：# 在 ENG 的国家焦点完成效果块中create_colonial_division_template = {subject = RAJ division_template = {name = "Colonial Infantry" division_names_group = RAJ_INF_01 regiments = {infantry = { x = 0 y = 0 }infantry = { x = 0 y = 1 }infantry = { x = 1 y = 0 }}support = {artillery = { x = 0 y = 0 }}}}。常见坑：1.scope 写错位置：此 effect 必须在宗主国的 country scope 下执行，subject 参数填附庸的 tag；新手常反过来在附庸的 scope 里调用并把 subject 填成自己，导致模板无法生成或逻辑错误。2.subject 国家不存在或不是附庸：若填写的 country tag 在游戏中尚未存在（exists = no）或与执行国不存在宗主-附庸关系，效果会静默失败且不报错，务必在外层用 [exists](/wiki/trigger/exists) 和 [has_autonomy_state](/wiki/trigger/has_autonomy_state) 做好前置检查。scope:COUNTRY，target:none。
set_division_template_cap = 暂时不知道。set_division_template_cap 常用于国策、决议或事件中，对特定精英师型（如近卫师、装甲师）设置编制上限，以模拟现实中稀有资源或精锐兵力的限制逻辑。例如在完成某国策后才允许组建有限数量的特种部队，强化游戏的战略取舍感。列如：# 完成国策后，允许最多 3 个精锐装甲师focus = {id = GER_elite_panzer_doctrine # ... completion_reward = {set_division_template_cap = {division_template = "Elite Panzer Division" division_cap = 3}}}。常见坑：1.模板名称必须完全一致（区分大小写与空格）：division_template 字段填写的字符串必须与游戏内实际模板名一字不差，哪怕多一个空格也会静默失败，上限不会生效且不报错，极难排查。2.省略 division_cap 不等于无限：不填 division_cap 时默认值为 1 而非无限制，若本意是取消限制应改用 clear_division_template_cap 而非依赖默认值。scope:COUNTRY，target:none。
set_division_template_lock = 暂时不知道。set_division_template_lock 常用于剧本型 mod 中，在特定国策或事件触发后锁定某支精锐师团模板，防止玩家或 AI 随意修改其编制，以维持剧本设计的战略意图。例如在开局隐藏效果中锁定"近卫师"模板，待解锁科技或完成特定国策后再予以解锁。列如：# 在某国策完成时锁定一个精锐师团模板complete_national_focus = {hidden_effect = {set_division_template_lock = {division_template = "Imperial Guard Division" is_locked = yes }}}# 在后续事件中解锁该模板country_event = {option = {set_division_template_lock = {division_template = "Imperial Guard Division" is_locked = no}}}。常见坑：1.模板名称大小写与空格必须与 division_template 定义块中的 name 字段完全一致，哪怕多一个空格或大小写不符都会导致命令静默失败，日志中不会报错，新手极难排查。2.忘记写 is_locked 字段时默认为 true（锁定），若本意是解锁模板却漏写或写错布尔值，会得到与预期完全相反的结果，测试时务必验证实际锁定状态是否符合预期。scope:COUNTRY，target:none。
delete_unit_template_and_units = { } = 删除编制及部队。
division_has_battalion_in_template = 暂时不知道。常用于检查某支师的模板是否包含特定的子单位类型，从而在focus、event或decision的available/trigger块中对特定编制的师做限制或解锁。例如在一个"装甲突破"国策中，可以要求玩家至少有一支包含坦克营的师模板才能触发：available = {any_division_template = {division_has_battalion_in_template = medium_armor}}。常见坑：1.直接写在国家 scope 下：新手容易忘记此 trigger 本身需要处于师模板 scope 内才能生效，直接在国家级 scope 下裸写 division_has_battalion_in_template = xxx 会导致条件永远不成立或报错，必须用 any_division_template/every_division_template 等迭代块包裹。2.混淆子单位类型名：传入的参数必须是 /common/units/ 下定义的 sub_unit 的真实 token 名（如 light_armor、motorized），拼写错误或使用显示名称（本地化字符串）会导致条件静默失败，不会给出任何报错提示。scope:(none)，target:none。
load_oob = 加载OOB文件。
transfer_units_fraction = { } = 转移部队比例。transfer_units_fraction 常用于傀儡独立、分裂内战或历史事件还原场景——例如某国从宗主国独立时，需要将一部分军队和库存装备移交给新生国家。也可用于玩家 mod 中模拟历史上的军队交接，如法国沦陷后维希法国继承残余兵力。列如：# 某国独立事件：将40%的陆军和20%的海军移交给新国家country_event = {id = my_mod.1} # 在 immediate 块中执行 immediate = {transfer_units_fraction = {target = FROM # 新独立的国家 size = 0.4 army_ratio = 0.4 navy_ratio = 0.2 air_ratio = 0.0 stockpile_ratio = 0.3 keep_unit_leaders_trigger = {has_country_flag = stay_with_original  # 标记保留的将领 }}}。常见坑：1.size 不是"保底"而是默认值：新手常误以为 size 是总量上限，实际上 army_ratio、navy_ratio、air_ratio、stockpile_ratio 各自独立覆盖 size，未单独指定的项才回退使用 size——漏写某个 ratio 并不代表该类型不移交，而是会按 size 比例移交。2.keep_unit_leaders_trigger 的 scope 易搞混：触发器内 THIS 是被评估的将领角色（Character scope），而非国家；FROM 才是目标（接收方）国家，ROOT 是发送方——写成 ROOT 判断接收国 flag 会导致逻辑完全相反。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
start_civil_war = { } = 爆发内战。start_civil_war 最常见于意识形态革命、政变或内乱事件链，例如当某国法西斯支持度过高时触发法西斯叛乱，或在国策完成后强制分裂出一个对立政权。通过 states 或 states_filter 可以精确划定叛乱方获得的领土，size 则控制叛乱方从原国家"分走"的资源与军队比例，让内战规模感更真实。列如：# 当民族主义支持度超过阈值时，触发内战事件 country_event = { id = my_mod.101 }# 在事件 option 中执行内战start_civil_war = { ideology = fascism size = 0.35 army_ratio = 0.4 states_filter = {is_core_of = FROM   # 叛乱方的核心省份优先划给叛乱政权 }keep_unit_leaders_trigger = {has_trait = politically_connected  # 有政治背景的将领留在原政府 }add_popularity = {ideology = fascism popularity = 0.1}}。常见坑：1.效果块内写法混淆：start_civil_war 的内部 ... effect list ... 区域是运行在叛乱方国家上的效果，而非原国家，新手常在此处误写原国家的 add_ideas 等效果，导致 ideas 被错误地加到叛乱政权而非预期国家。2.states 与 states_filter 同时使用时顺序理解有误：states 是手动指定州列表，states_filter 是对"脚本中已指定要给叛乱方的州"再做过滤触发器筛选，两者并非简单叠加；若不加 states 直接只写 states_filter，过滤器实际上没有任何候选对象可筛，内战将按默认逻辑随机分配领土，而非按预期过滤。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_civil_war_target = 添加内战目标。在内战事件或 national focus 触发内战后，需要让双方阵营相互识别对方为内战交战目标时使用此命令。典型场景是 mod 中自定义内战流程，确保分裂出来的新国家与原国家正确建立内战关系，使 AI 和玩家双方都能看到对方。列如：# 在内战触发事件的 immediate 块中country_event = {id = my_civil_war.1 immediate = {add_civil_war_target = FROM  # FROM 为分裂产生的叛军国家 }}。常见坑：1.不在 COUNTRY scope 下调用：此命令仅在国家 scope 中有效，若误放在 STATE 或 CHARACTER scope 内会导致脚本报错或静默失效，务必确认执行块的当前 scope。2.误以为只需单侧调用：官方描述明确该命令会同时向双方添加关系，因此不需要在叛军和原国家两侧各写一次——重复调用反而可能导致状态异常。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
has_army_manpower = { size > 兵力人数 } = 陆军现役兵力大于或小于多少 
has_deployed_air_force_size = { size > 兵力人数 } = 部署的飞机数量大于或少于多少
hold_election = 立即在目标国家强制举行选举。
kill_ideology_leader = 击杀当前意识形态领导人并使其完全移除，政党下一顺位人物将成为新领导人。kill_ideology_leader常用于事件中"政党领袖下台/死亡"的桥段，例如某国在内战后清洗旧执政党领导人，或通过焦点强制更换意识形态代言人。该命令会让指定意识形态的政党领袖退出舞台，由候补人物自动接任，无需手动指定继任者。列如：country_event = {id = example.1 option = {name = example.1.a kill_ideology_leader = {ideology = fascism}}}。常见坑:1.未区分"政党领袖"与"国家领袖"：此命令移除的是意识形态的政党领袖，而非当前执政的国家领袖；若目标人物同时是国家领袖，需要额外处理，否则执政人物不会因此命令自动卸任。2.候补人物不存在时无效果：若该意识形态下没有预先定义第二顺位的候补领袖，命令执行后政党领袖位置可能直接空缺或出现异常，务必在 characters 块中提前配置候补人选。scope:COUNTRY，target:none。
load_focus_tree = 设置国家使用的国策树，并保留已完成的共享国策。load_focus_tree最常用于国策触发国家转型的场景，例如某国完成特定国策后意识形态发生根本性转变、切换到完全不同的国策树。利用keep_completed或copy_completed_from可以让玩家在切换树时保留已有成果，避免进度归零带来的体验割裂。列如：load_focus_tree = {tree = persian_imperial_focus_tree keep_completed = yes}。常见坑：1.忘记 tree = 字段直接写树名：load_focus_tree 必须使用块语法（花括号）并在内部指定 tree = 树名，若直接写成 load_focus_tree = 树名 则为旧式写法，在某些版本下行为不一致甚至报错，建议统一使用块语法。2.copy_completed_from 目标国家不存在时静默失败：若指定的国家标签在触发时已不存在于当局（如已被吞并），游戏不会报错但不会复制任何进度，新手常以为是 keep_completed 的问题而反复排查错误方向，应在使用前用 [exists](/wiki/trigger/exists) 做存在性判断。scope:COUNTRY,target:none.
set_popularities = 设置国家所有意识形态的支持率（未指定的意识形态支持率将被归零）。set_popularities常用于事件或国策触发后彻底重置一国的意识形态版图，例如模拟政变、革命或和平演变剧情。与add_popularity的逐步增减不同，它一次性覆盖所有意识形态支持率，适合需要"从零开始"的场景。列如：country_event = {id = my_mod.5 immediate = {set_popularities = {democratic = 20 communism = 35 fascism = 30 neutrality = 15}}}。常见坑：1.总和必须精确为 100：所有列出意识形态的数值之和若不等于 100（包括小数累计误差），游戏会直接报错或静默失效；未列出的意识形态会被自动归零，因此不能只写想改的那几项然后期望其余保持原值。2.在非 COUNTRY scope 中调用会失效：该命令只能在国家 scope 下执行，若在 every_owned_state 等州级循环体内误写此命令，脚本不会报显式错误但效果不会生效，排查时极易遗漏。scope:COUNTRY，target:none。
set_political_party = 设置国家内特定政党的支持率。
十一、 情报、占领与抵抗
create_intelligence_agency = { } = 建立情报机构。
add_intel = { } = 增加情报值。
run_operation = { } = 执行间谍行动。
has_done_operation = { } = 检查行动状态。
add_collaboration = { } = 增加合作度。
set_collaboration = { } = 设置合作度。
create_collaboration_government = { } = 建立合作政府。
set_occupation_law = { } = 设置占领法。
set_occupation_law_where_available = 批量设置占领法。
add_resistance = 增加省份抵抗度。
set_resistance = 设置省份抵抗度。
start_resistance = 开启省份抵抗。
cancel_resistance = 取消省份抵抗。
add_resistance_target = { } = 增加抵抗基础值。
add_compliance = 增加省份服从度。
set_compliance = 设置省份服从度。
has_done_agency_upgrade = 检查情报机构升级。
add_decryption = 增加对目标国的密码破译进度。amount（固定值）和ratio（比例）二选一，不可同时填。target必须是存在的国家。
add_operation_token = 为针对某国的行动添加代币标记。tag是对象国（非己方），token大小写敏感。
create_operative_leader = 生成特工。bypass_recruitment = no，时进入招募池；若同时 available_to_spy_master = no 则特工永远不可用。需先建立情报机构。
capture_operative = 俘虏指定特工。
free_operative = 释放指定特工。
free_random_operative = 释放由指定国家俘虏的某阵营的随机被俘特工。
harm_operative_leader = 伤害特工（指定数值会受到修正系数的影响）。
kill_operative = 击杀特工（这将暂时锁定其占用的特工槽位）。
turn_operative = 使特工被指定国家策反。
十二、 流亡、自治与附属
create_legation = { } = 建立公使馆。
remove_legation = 撤销公使馆。
add_legitimacy = 增加合法性。
set_legitimacy = 设置合法性。
has_legitimacy = 检查合法性。
is_in_exile = 检查流亡状态。
set_exile_host = { } = 设置流亡东道主。
release_country = 释放独立国家。
release_puppet = 释放傀儡国家。release_puppet事件或国策树中，让一个大国将其占领的领土以傀儡国形式释放，例如战后和平谈判、殖民地独立或历史性分裂事件。调用时必须在目标国家的scope内执行，效果会自动将执行者所拥有（own）的、属于目标国的州省转交并建立傀儡关系。列如：在一个事件option中，让GER把POL作为傀儡释放option = {name = my_event.1.a GER = {release_puppet = POL}}。常见坑：1.Scope 写反：release_puppet 必须在宗主国（拥有州省的国家）的 scope 下执行，写成在被释放国的 scope 里调用会导致命令无效甚至报错，新手常把 THIS 和目标国搞混。2.没有拥有对应州省：该 effect 只会划转执行国**own（拥有）**的州省，而非 control（控制）的州省。如果宗主国只是占领而没有实际拥有那些州省，释放出来的傀儡将没有任何领土，形成空壳国。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
release_autonomy = { } = 释放为自治领。release_autonomy最常见于外交国策、决议或事件里将某国从直接控制转变为自治领、傀儡等不同层级的自治状态。列如:ENG = {release_autonomy = {target = RAJ autonomy_state = autonomy_dominion freedom_level = 0.4 release_non_owned_controlled = yes}}。常见坑：1.忘记指定 release_non_owned_controlled：如果目标国的部分领土被己方控制但不属于己方，不加该字段默认为 no，这些省份将不会被纳入新自治国，导致版图残缺甚至脚本静默失败，新手很难察觉。2.scope 写错位置：release_autonomy 必须在宗主国的 scope 下执行（即谁来"给予"自治），而非在目标国 scope 下调用；初学者常误将其写在 RAJ = { ... } 内部，导致游戏报错或效果无效。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
release_puppet_on_controlled = 释放控制区为傀儡。release_puppet_on_controlled常用于战后和平条约或傀儡的场景，例如某国在内战/战争结束后，需要用自己控制或占领的土地释放一个新傀儡国，而不必先完成正式吞并。它的优势在于可以把占领中但尚未正式割让的州也纳入傀儡国领土，省去先annex_country再释放的繁琐步骤。常见坑：混淆"拥有"与"控制"：该 effect 同时使用 owner 和 controller 的州，但如果作用 scope 的国家既不拥有也不控制目标州，对应州会被跳过而非报错——新手常以为"只要曾经占领过"就够，实际上释放时刻必须处于控制状态，否则新傀儡会缺少预期领土。列如：德国在占领法国后，将维希法国作为傀儡释放（含控制州）GER = {release_puppet_on_controlled = FRA}。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
release_country_on_controlled = 释放控制区为独立国家。
set_autonomy = { } = 设置自治状态。set_autonomy常用于mod中处理宗主-附庸关系的剧本事件，例如战后和约、国策树触发的独立/吞并流程，或模拟历史上殖民地自治进程。以下示例展示宗主国通过国家焦点将附庸升格为傀儡：set_autonomy = {target = PHI autonomy_state = autonomy_puppet freedom_level = 0.4 end_wars = yes end_civil_wars = yes}。常见坑：1.target 填写错误导致无效：target 字段必须填写真实存在的国家标签（如 ENG），不能填 scope 关键字（如 THIS、ROOT）——scope 关键字只在 set_autonomy 所在的上下文 scope 层生效，而 target 要求明确的国家标签或变量引用，混淆两者会导致效果静默失效。2.忽略战争状态导致异常：end_wars 和 end_civil_wars 默认均为 yes，若目标国正处于战争中且不希望强制结束战争，必须显式写明 end_wars = no，否则可能意外终止与设计无关的战争，造成难以排查的逻辑 bug。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
add_autonomy_score = { } = 增加自治度分数。add_autonomy_score常用于宗主国与附庸国关系的mod场景，例如在宗主国完成某个国策或决议后立即给附庸国增减自治分数，配合本地化key向玩家解释分数来源。特别适合制作"殖民地独立路线"或"帝国整合路线"类mod，通过剧情事件动态调整自治进程节奏。列如：every_subject_country = {limit = {has_autonomy_state = autonomy_colony}add_autonomy_score = {value = -30 localization = "DECISION_COLONIAL_CONTROL_SCORE"}}。常见坑：1.value 正负方向混淆：正值是增加自治分数（推动附庸走向独立），负值是减少。新手常误以为"给宗主国好处"就该填正数，结果反而加速了附庸独立进程。2.localization 缺失导致显示乱码：localization 字段需要在对应的 .yml 本地化文件中有实际定义的 key，若忽略或拼写错误，游戏内自治界面的变动提示会显示原始 key 字符串而非可读文本，影响玩家体验。scope:COUNTRY，target:none。
has_autonomy_state = 检查特定自治状态。
autonomy_state = 检查自治等级。
compare_autonomy_progress_ratio > = 检查自治度进度比例。
十三、 军工、科技与装备
unlock_mio = 解锁军工组织。
add_mio_fund = { } = 增加MIO资金。
add_mio_design_team_size = { } = 增加设计团队规模。
set_mio_task = { } = 设置MIO任务。
has_mio = 检查MIO状态。
add_tech_bonus = { } = 添加科技加成。
set_technology = { 要添加的科技代码 = 1 } = 添加科技
create_equipment_variant = { } = 创建装备变体（含 name, type, modules, upgrades）。
add_equipment_production = { } = 添加装备生产线。
create_ship = { } = 创建舰船。
add_equipment_to_stockpile = { } = 增加装备库存。
create_license_production = { } = 授权生产。
has_license = { } = 检查生产授权。
has_equipment = { } = 检查库存装备数量。
num_of_factories > 工厂数大于多少
industrial_complex > 民用工厂大于多少
arms_factory > 军用工厂大于多少
dockyard > 海军船坞大于多少
has_manpower > 人力大于多少
has_army_manpower = { } = 检查陆军现役兵力。
modules = {} / upgrades = {} = 装备变体内部核心参数。在create_equipment_variant = {} 内部使用。modules = {} 定义各槽位安装的具体模块（如坦克的炮塔、发动机）；upgrades = {} 定义装备变体的具体升级选项数值（如 tank_reliability_upgrade = 3）。
add_equipment_bonus = 为国家添加指定的装备研发加成（可使用本地化键或特殊项目名称作为描述）。
add_equipment_subsidy = 为国家添加装备生产补贴。
add_scientist_level = 为作用域内的科学家角色在特殊项目专业领域增加等级。
add_scientist_trait = 为作用域内的科学家角色添加特质。
create_production_license = 创建装备生产授权（若选择条件未能匹配任何变体，则不会创建授权）。
inherit_technology = 从目标国家复制其科技状态至当前国家。
reduce_focus_completion_cost = 降低完成特定国策所需的成本（支持脚本常量）。
send_equipment_fraction = 暂时不知道。send_equipment_fraction常用于mod中模拟宗主国向附庸/盟友紧急援助装备的场景，例如在某事件触发后将己方库存的一定比例武器移交给目标国家。也适合用于内战分裂时让分裂出的新国家继承原国家部分军备，避免其白手起家。列如：宗主国在事件中援助附庸国装备 country_event = {id = my_mod.1 option = {name = my_mod.1.a # 以 FROM 为援助目标，转移己方 20% 的装备 send_equipment_fraction = {target = FROM value = 0.2}}}。常见坑：1.忽略 value 的含义是"分数"而非"数量"：新手常误以为 value = 50 是转移 50 件装备，实际上该字段是 0 到 1 之间的比例（代码会强制钳位），填大于 1 的数相当于转移全部库存，与预期逻辑完全不符。2.target 只能填固定 scope 关键字：target 不支持直接写国家标签（如 GER），必须使用 FROM、ROOT、PREV 等 scope 指针；若在错误的上下文中引用了无效 scope，装备会静默失败且不报错，极难排查。scope:COUNTRY，target:THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL。
set_equipment_fraction = 按比例修改国家所有装备的库存数量。set_equipment_fraction 常用于事件或决议中模拟战争损耗、封锁物资效果，或在游戏开局强制设置某国装备库存比例以达到平衡性目的。例如在一个"经济崩溃"事件中，将某国所有装备数量按比例大幅缩减：列如：country_event = {id = my_mod.5 # ... option = {name = my_mod.5.a # 触发后装备存量降至原来的30% set_equipment_fraction = 0.3}}。常见坑：1.误用小数范围：该参数表示的是比例因子（factor），传入 1.0 表示维持原状，新手容易误传整数（如 30）误以为是百分比，实际上会导致装备数量暴增至极端值。2.忽略 scope 限制：set_equipment_fraction 只能在 COUNTRY scope 下执行，若写在 STATE scope（例如 every_owned_state 的内部块）中则会静默失效，脚本不会报错但效果完全不生效，排查时极易遗漏。scope:COUNTRY，target:none。
set_equipment_version_number = 将给定装备类型的当前版本号更改为指定数值 N。
set_grand_doctrine = 激活（解锁并分配）指定的主学说（Grand Doctrine）。set_grand_doctrine 常用于国策树、决策事件或剧本触发器中，当某国完成特定历史节点时自动解锁并激活指定的大条令（grand doctrine），无需玩家手动在条令界面操作。例如德国完成"闪击战"相关国策后自动赋予对应大条令：focus = {id = GER_blitzkrieg_focus ... completion_reward = {set_grand_doctrine = mobile_warfare}}。常见坑：1.直接在 STATE scope 下调用：该 effect 仅支持 COUNTRY scope，若在州事件或 every_owned_state 内直接调用会导致脚本报错或静默失效，必须确保执行块位于国家 scope 下。2.传入不存在的大条令键名：set_grand_doctrine 的值必须是 00_grand_battle_plan.txt 等条令文件中实际定义的 grand_doctrine 键名，拼写错误或使用普通子条令名称不会有任何提示，但效果不会生效，调试时极易遗漏。scope:COUNTRY，target:none。
set_sub_doctrine = 激活（解锁并分配）指定的子学说（Subdoctrine）。set_sub_doctrine 常用于国家焦点、决策或事件中，为玩家或 AI 国家自动解锁并装备特定的子教义，免去手动在界面中点选的麻烦。例如在一个"闪电战改革"焦点中，完成焦点后直接赋予德国机动步兵子教义：focus = {id = GER_blitzkrieg_reform ... completion_reward = {GER = {set_sub_doctrine = mobile_infantry}}}。若同一个track在多个folder中重复出现，则需使用扩展写法，指定folder和track以避免系统分配到错误的槽位。常见坑：1.忽略 track 索引从 0 开始：track 字段的编号是 folder 内所有 track 的全局顺序索引（从 0 起算），而非仅匹配该子教义类型的 track 编号。若 folder 中有"步兵—装甲—装甲—作战"四条 track，想指定第二条装甲 track 必须写 track = 2 而非 track = 1，否则会赋予到错误的槽位。2.简单写法在多 folder/多 track 场景下行为不可控：直接写 set_sub_doctrine = mobile_infantry 时，游戏会自动匹配第一个符合条件的 track，若 mod 中同一个子教义出现在多处，极易赋予到非预期的位置，此时必须切换到扩展写法并明确指定 folder 与 track。scope:COUNTRY，target:none。
steal_random_tech_bonus = 从目标国家窃取一个随机的、有限次数的科技加成（仅限你已领先的科技类别）。
unlock_subunit = 为国家解锁指定的子单位（Subunit）。
unlock_tactic = 为国家解锁指定的战斗战术（Combat Tactic）。
十四、 高级机制 (权力平衡/边境战争/AI)
set_power_balance = { } = 设置权力平衡值。
add_power_balance_side = { } = 增加平衡倾向。
get_power_balance_value = 获取平衡数值。
start_border_war = { } = 启动边境战争。start_border_war常用于制作历史事件mod中模拟局部边境冲突（如诺门罕战役、查科战争等），让两国在不触发全面战争的前提下通过小规模省份争夺决出胜负。on_win/on_lose/on_cancel三个回调事件是整个冲突结局分支的驱动核心，通常配合专属事件链实现不同结局。列如：触发苏日边境冲突（在 JAP scope 下调用）start_border_war = {change_state_after_war = no combat_width = 60 minimum_duration_in_days = 30 attacker = {state = 527 num_provinces = 3 on_win   = jap_soviet_border.10 on_lose  = jap_soviet_border.11 on_cancel = jap_soviet_border.12 modifier = 0.3 dig_in_factor = 0.8 terrain_factor = 0.7 }defender = { state = 408 num_provinces = 3 on_win   = jap_soviet_border.20 on_lose  = jap_soviet_border.21 on_cancel = jap_soviet_border.22}}。常见坑：1.两个 state 必须互相接壤：若 attacker 和 defender 所指定的州不共享陆地边界，效果会静默失败且不报错，新手往往误以为是事件触发条件问题而长时间排查错误方向。2.on_win/on_lose 回调对象混淆：attacker 的 on_win 事件触发的 scope 是攻击方国家，defender 的事件触发的 scope 是防守方国家，若在回调事件中不加 [save_event_target_as](/wiki/effect/save_event_target_as) 保存对手引用，就很难在事件内操作对方国家，导致结局事件逻辑残缺。scope:any，target:none。
cancel_border_war = { } = 取消边境战争。cancel_border_war 常用于事件驱动的外交 mod 中，当玩家通过谈判、停战协议或第三方干涉等剧情选项强制终止边境战争时触发。例如在某国接受调停的 option 块中调用，使双方边境战争立即结束而不产生正常胜负结算：option = {name = border_war_ceasefire.opt_a cancel_border_war = yes add_political_power = -50}。常见坑：1.忽略 scope 对象：此 effect 的 scope 为 any，但实际执行时必须确保脚本上下文能够定位到正确的两个 state，若直接写在国家 scope 下而未指定具体州，可能导致命令静默失效而无任何报错。2.与 finalize_border_war 混用：新手常将"取消"与"结算"混淆，cancel_border_war 不会产生领土或胜负变化，若误用在本应结算的场景中，会导致边境战争白打、双方状态数据残留异常。scope:any，target:none。
has_border_war_between = 检查边境战争。has_border_war_between 常用于边境战争相关的事件或决策中，用来检查两个特定地块之间是否正在进行边境冲突，从而决定是否触发后续外交事件、允许第三方介入或解锁特定选项。例如在一个"调停边境冲突"的决策中，可以用它作为 available 条件，确保只有边境战争确实存在时才能触发调停：available = {has_border_war_between = {state_1 = 500 state_2 = 501}}。常见坑：1.state 填写顺序无严格要求，但两个 state 必须真实相邻且存在边境战争，若填入的地块没有共享边界或当前根本没有边境战争，trigger 永远返回 false，容易误以为脚本写错而反复排查无果。2.作用域不影响结果，但两个 state 参数必须填写实际 state ID 或合法的变量/scope 引用，新手常误写成国家 tag 或省份 ID（province ID），导致判断失效且不报错，难以定位问题。scope:any，target:any。
finalize_border_war = 正式结算边境战争（触发胜负判定）。与cancel_border_war（无条件撤销）语义不同。需先用has_border_war_between确认战争存在。finalize_border_war 常用于 mod 中设计边境战争的结算逻辑，例如在某一方达成特定条件（人员伤亡阈值、外交事件触发）后强制终结边境冲突，而不依赖原版的自动判定流程。典型场景是在事件的 option 块中，玩家选择"接受停火"后立即结算或取消边境战争。列如：# 某停火事件的选项块option = {name = border_war_event.1.a trigger = {has_border_war_between = {state_a = 42 state_b = 67}}finalize_border_war = yes custom_effect_tooltip = border_war_ceasefire_tt}。常见坑：1.未检查边境战争是否存在就直接调用：若目标州之间并不存在活跃的边境战争，直接执行 finalize_border_war 可能导致脚本错误或静默失败，务必先用 has_border_war_between 做条件保护。2.scope 理解偏差导致结算对象不明确：该 effect 支持 any scope，但实际结算的是哪场边境战争取决于上下文（如 start_border_war 中设置的州），若 mod 中存在多场并发边境战争，需确保当前执行上下文能唯一定位到目标边境战争，否则结算行为可能与预期不符。scope:any，target:none。
has_border_war_with = 检查边境战争状态。has_border_war_with 常用于边境战争相关事件或决策的触发条件，例如判断某国是否正与特定邻国发生边境冲突，从而激活外交调停、增援或结束边境战争的决策链。在以下示例中，当一个国家与德国存在边境战争时，才允许触发某项决策：available = {has_border_war_with = GER}。也可以在STATE scope下检查某州是否正处于边境战争状态，用于限制建设或征兵类效果的触发。常见坑：1.Scope 混用：新手容易在 COUNTRY scope 下写了针对 STATE 的判断逻辑（或反之），导致条件永远不满足。使用前务必确认当前脚本块所处的 scope 是 STATE 还是 COUNTRY，再决定 target 填写州 tag 还是国家 tag。2.误以为可检测普通战争：has_border_war_with 仅针对边境战争（Border War）机制，对通过 declare_war_on 发起的正式战争无效，若需检测正式战争应改用其他 trigger。scope:STATE, COUNTRY，target:any。
has_not_initiated_border_incident_with_ROOT = 检查未发起边境事件。
add_ai_strategy = { } = 添加AI战略（含 type, id, value）。
has_deployed_air_force_size = { } = 检查部署飞机数量。
add_faction_influence_ratio = / faction_influence_ratio = 派系影响力控制。add_faction_influence_ratio改变国家在派系斗争中的影响力百分比；faction_influence_ratio用于条件判断，检查当前派系影响力是否满足阈值。
十五、直接添加
add_fuel = 增加国家燃料。负值扣除行为可能因钳位逻辑不符预期，需测试。
add_nuclear_bombs = 增加核弹储备。不支持负值扣除。仅COUNTRY scope有效。
add_scaled_political_power = 按两国IC差距缩放给予政治点数。参照国选错（如ROOT自身）会导致差值为零、效果归零。
add_war_support = 添加战争支持度
add_research_slot = 增加研究槽数
add_political_power = 添加政治点数
add_doctrine_cost_reduction = 给予有限次教义研究费用折扣。必须指定category（如 land_doctrine），uses控制次数，cost为折扣比例。

补充
has_dlc = ""
has_stability < = 稳定度大于或小于多少
any_war_score = <> =检查战争得分。
army_experience = 检查陆军经验？
navy_experience = 检查海军经验？
air_experience = 检查空军经验？
strength_ratio = {tag  ratio} = 检查军力对比。
rule = { ... } = 添加底层规则设定（直接写在国家精神或效果下，无需嵌套在 modifier 块内，如 can_join_factions = no）。

for_each_scope_loop = {
	#for_each_scope_loop = 遍历数组，将作用域切换到数组中的每个元素，然后执行内部效果。
	#array = global.monroe_doctrine_countries_to_destabilize = 指定要遍历的全局数组（里面存的是之前选定的门罗主义目标国家）
	#对遍历到的每个国家，3小时后发送国家事件
	#原版为什么用数组而不用 every_country？因为门罗主义的目标国家是玩家之前通过决议手动选定的，不是"所有满足某条件的国家"。这些国家被选中后存入了 global.monroe_doctrine_countries_to_destabilize 数组。触发时只需遍历这个数组即可，无需重新检查条件。
    array = global.monroe_doctrine_countries_to_destabilize
    country_event = {
        id = wuw_GER_monroe.13
        hours = 3
    }
}

--------------------------------------
用户暂时未理解其作用的代码

for_each_scope_loop = {
	array = malaya_states
		if = {
			limit = { is_controlled_by = FROM }
	    	add_to_array = { array = ROOT.limited_war_states value = THIS }
	}
}
--------------------------------------

核心避坑指南（使用情况与报错排查）
1.release_country 的致命误区：
错误：在 option 或 complete_effect 中写 release_country = TAG。引擎会报 Unknown effect-type，因为它是触发器(Trigger)而非效果(Effect)。
正解：释放独立国家必须组合使用：先 release_puppet = TAG，紧接着 set_autonomy = { target = TAG autonomy_state = autonomy_free }。
2.作用域内滥用 limit：
错误：293 = { limit = { ... } }。省份作用域切换内绝对不能直接写 limit。
正解：必须用 if 包裹条件，再在外部执行效果：
3.hidden_effect 的位置崩溃：
错误：将 hidden_effect 直接裸露在 country_event = { } 的根节点大括号内，会导致引擎解析大括号时彻底崩溃。
正解：hidden_effect 必须塞进 immediate 或每一个 option 的内部。
新闻事件防刷屏机制：
如果要给全球发新闻，后台用 every_country 遍历发 country_event 调用 news_event 时，该 news_event 绝对不能加 major = yes，否则会引发二次广播导致严重刷屏。
本国看+他国选的终极优解：只写一个 news_event，通过选项的 trigger = { tag = ROOT } 和 trigger = { NOT = { tag = ROOT } } 来完美分流，节省内存且不会错乱。
clear_event_target 报错：
若报 Invalid effect 'clear_event_target'，请检查是否拼写错误，或当前作用域不支持该操作。通常用于清除全局或当前国家作用域保存的 target。
4.决议 allowed 触发器限制：
在决议（Decisions）中，allowed 块仅支持极少数底层触发器（如 original_tag、tag、has_dlc 等）。它不支持 is_ai 和 has_country_flag。要使用这些条件，必须将它们移动到 visible（控制UI是否显示）或 available（控制是否可点击）块中。
5.free_building_slots避坑，在涉及检查省份建筑槽位时，不可用size > 0，这在游戏里显示的是可建造0个XXX。



2.0 on_actions（全局钩子系统）
【概念与用途】
术语介绍：全局监听与自动触发框架。
是什么：它是游戏引擎底层的监听机制，并非玩家直接交互的界面，而是引擎在特定时刻（如游戏启动、宣战、省份易手）自动扫描并执行预设代码块的系统。
什么情况下会用到：当你需要实现“当某事发生时，自动执行某段代码”的逻辑时（例如：省份被占领时自动触发事件、宣战时自动移除民族精神、每月自动计算变量）。
为什么用：事件（Events）和决议（Decisions）需要玩家手动触发或满足特定条件轮询，而 on_actions 能够精准捕捉引擎的底层状态变化，实现无缝的后台自动化逻辑，是制作复杂国策、动态修正和自动化事件链的核心枢纽。

【基础结构与核心代码块】
on_actions = { } = 根节点，所有钩子必须嵌套在此内部。
on_钩子名称 = { } = 钩子定义块，指定监听的具体事件（如 on_declare_war）。
effect = { } = 效果执行块，包裹触发后实际执行的代码。
random_events = { } = 随机事件块，用于按权重随机触发事件（常用于 on_justifying_wargoal_pulse 等脉冲钩子）。
trigger = { } = 条件触发块，部分钩子支持，只有满足 trigger 条件时才会执行 effect。

【核心钩子与作用域详解】
（⚠️注：ROOT/FROM/FROM.FROM 的作用域在不同钩子中完全不同，写错会导致代码静默失效或报错！）

一、 通用与时间类
on_startup = { }
术语介绍：游戏启动钩子。
执行效果：游戏加载进入地图的瞬间触发。每个国家都会作为 ROOT 执行一次。常用于初始化全局数组、设置初始变量、添加开局建筑或动态修正。
避坑：由于对每个国家都执行，若写 `every_country` 会导致执行次数呈平方级增长，严重拖慢开局速度。必须用 `TAG = { }` 或 `original_tag = TAG` 锁定特定国家。

on_daily / on_daily_TAG = { }
术语介绍：每日触发钩子。
执行效果：每天触发一次。`on_daily_TAG`（如 `on_daily_GER`）仅对特定国家触发。常用于每日结算变量、检查每日条件（如瑞典公交车成就）。

on_weekly / on_weekly_TAG = { }
术语介绍：每周触发钩子。
执行效果：每周触发一次。常用于每周结算经济、更新数组、检查周常任务进度。

on_monthly / on_monthly_TAG = { }
术语介绍：每月触发钩子。
执行效果：每月触发一次。最常用的时间钩子，用于月度结算政治点数、更新民族精神变量、推进国策后台逻辑。

二、 战争与外交类
on_declare_war = { }
术语介绍：宣战钩子。
作用域：ROOT = 宣战国（发起方），FROM = 被宣战国（防守方）。
执行效果：当两国正式进入战争状态时触发。常用于宣战时移除互不侵犯条约、触发阵营参战事件、添加战时民族精神。

on_war_relation_added = { }
术语介绍：战争关系建立钩子。
作用域：ROOT = 攻击方，FROM = 防守方。
执行效果：与 on_declare_war 类似，但包含因阵营卷入、保证独立等被动参战的情况。常用于处理被动参战时的后台逻辑（如德国梅福账单结算）。

on_war = { }
术语介绍：国家进入战争钩子。
作用域：ROOT = 参战国。
执行效果：当一个国家首次进入战争状态时触发（若已处于战争中则不会对其他国家再次触发，除非先和平）。常用于触发“国家进入战争”的全国性事件或广播。

on_peace = { }
术语介绍：和平钩子。
作用域：ROOT = 参战方。
执行效果：当国家退出所有战争（或达成和平）时触发。常用于清除战时标记、恢复和平民族精神。

on_capitulation = { }
术语介绍：投降/沦陷钩子。
作用域：ROOT = 投降国，FROM = 胜利国。
执行效果：当国家投降进度达到100%停止抵抗时触发。常用于触发流亡政府事件、将领逃亡事件、移除投降国核心。

on_capitulation_immediate = { }
术语介绍：投降瞬间钩子。
作用域：ROOT = 投降国，FROM = 胜利国。
执行效果：在投降判定生效的同一瞬间触发，早于 on_capitulation。常用于在省份控制权转移前锁定某些省份状态。

on_annex = { }
术语介绍：吞并钩子。
作用域：ROOT = 执行吞并的国家，FROM = 被吞并的国家。
执行效果：当国家被完全吞并从地图上移除时触发。常用于触发九国条约事件、继承被吞并国的将领或资源。

三、 阵营与附属类
on_create_faction = { }
术语介绍：创建阵营钩子。
作用域：ROOT = 阵营创建者。
执行效果：当国家创建新阵营时触发。

on_offer_join_faction = { }
术语介绍：邀请加入阵营钩子。
作用域：ROOT = 阵营领袖，FROM = 被邀请国。
执行效果：当阵营领袖邀请他国加入时触发。

on_join_faction = { }
术语介绍：加入阵营钩子。
作用域：ROOT = 加入阵营的国家，FROM = 阵营领袖。
执行效果：当国家正式加入阵营时触发（包括通过代码效果强制加入）。常用于添加阵营共享科技组、赋予阵营民族精神。

on_leave_faction = { }
术语介绍：退出阵营钩子。
作用域：ROOT = 退出阵营的国家，FROM = 阵营领袖。
执行效果：当国家退出阵营时触发。常用于移除阵营增益、触发外交惩罚事件。

on_puppet = { }
术语介绍：傀儡钩子。
作用域：ROOT = 被傀儡的国家，FROM = 宗主国。
执行效果：通过和平会议或代码将国家变为傀儡时触发。

on_release_as_puppet = { }
术语介绍：释放傀儡钩子。
作用域：ROOT = 被释放的国家，FROM = 原宗主国。
执行效果：在和平时期通过占领区菜单释放傀儡时触发。

on_subject_free = { }
术语介绍：附属国独立钩子。
作用域：ROOT = 获得独立的附属国，FROM = 原宗主国。
执行效果：当附属国脱离宗主国控制获得完全独立时触发。

四、 领土与省份类
on_state_control_changed = { }
术语介绍：省份控制权变更钩子。
作用域：ROOT = 新控制者，FROM = 旧控制者，FROM.FROM = 省份ID（State Scope）。
执行效果：当省份的军事控制权发生转移时触发（注意：是控制权 Controller，不是所有权 Owner）。常用于触发游击队事件、更新基建修正、处理长城等特殊省份逻辑。
避坑：FROM.FROM 是省份作用域，不能直接写 `limit`，必须用 `if = { limit = { FROM.FROM = { ... } } }` 包裹。

五、 政治与选举类
on_ruling_party_change = { }
术语介绍：执政党变更钩子。
作用域：ROOT = 变更国家。
执行效果：当国家执政意识形态发生改变时触发。常用于切换动态修正（如日本陆军/海军精神切换）、更改政党名称。

on_new_term_election = { }
术语介绍：新任期选举钩子。
作用域：ROOT = 选举国家。
执行效果：民主国家举行大选时触发。常用于触发选举随机事件。

【避坑指南（on_actions 专属）】
1. 作用域错乱：on_state_control_changed 的 FROM.FROM 是省份，若在此钩子下直接写 `has_idea = xxx` 会报错或失效，必须先切回国家作用域（如 `ROOT = { has_idea = xxx }`）。
2. on_startup 性能杀手：在 on_startup 中使用 `every_country` 或 `every_state` 必须极度谨慎。如果是给特定国家初始化数组，务必写成 `XXX = { every_state = { ... } }`，而不是 `every_country = { limit = { tag = XXX } every_state = { ... } }`。
3. 新闻事件刷屏：如果在 on_actions 中通过 `every_country` 遍历发送 `news_event`，该 news_event 绝对不能加 `major = yes`，否则会导致每个国家都触发一次全球广播，造成严重刷屏。
4. 钩子合并机制：引擎会自动合并 `common/on_actions/` 目录下所有文件的同名钩子。你可以新建一个文件写 `on_declare_war = { effect = { ... } }`，它会和原版文件的 on_declare_war 合并执行，无需担心覆盖，但要注意执行顺序（通常按文件名字母顺序加载）。

本地化与UI控制 (YML)
字体颜色
§R123§! = 123
B = 深蓝色
C = 天蓝色
G = 绿色
L = 灰色
O = 橙色
R = 红色
Y = 黄色
\n = 强制换行符。 \n = 文本描述进入下一行，例如：123c\n456

---

# 动态更改国家名字/颜色/旗帜（Cosmetic Tag）

Cosmetic tag（装饰性标签）可以在游戏中动态切换一个国家的显示名、地图颜色、UI颜色和旗帜，而不需要改变实际tag。

## 1. 定义cosmetic tag

文件位置：`common/countries/cosmetic.txt`（或任意txt）

```pdx
cosmetic_tag = {
    # cosmetic tag ID（自定义，不能和真实tag重名）
    YYI_cosmetic_empire = {
        # 国家名本地化key
        name = "YYI_cosmetic_empire_NAME"
        adjective = "YYI_cosmetic_empire_ADJ"
        
        # 地图颜色（在地图上显示的颜色）
        color = rgb { 139 0 0 }
        
        # UI颜色（界面上国家名的颜色）
        color_ui = rgb { 200 50 50 }
        
        # 2D旗帜（大/中/小旗帜的GFX名）
        # 留空则沿用原国家旗帜
        # large = GFX_YYI_flag_large
        # medium = GFX_YYI_flag_medium
        # small = GFX_YYI_flag_small
    }
}
```

## 2. 在游戏中使用

```pdx
# 设置cosmetic tag（国策完成奖励/事件效果里）
set_cosmetic_tag = YYI_cosmetic_empire

# 清除cosmetic tag（恢复原样）
set_cosmetic_tag = no
```

## 3. 本地化

```yaml
l_simp_chinese:
 YYI_cosmetic_empire_NAME: "神圣莉维妮娅帝国"
 YYI_cosmetic_empire_ADJ: "神圣莉维妮娅帝国"
```

## 4. 颜色说明

- `color = rgb { R G B }`：地图上的领土颜色，每个值0-255
- `color_ui = rgb { R G B }`：界面上国家名的颜色
- 也可以用HSV：`color = hsv { H S V }`

## 5. 常见用途

- 国家改名（如"共和国"变"帝国"）
- 更换旗帜（不同意识形态/不同时期用不同旗帜）
- 更换地图颜色（占领首都后变色等）
- 傀儡国/附庸国换名换旗

[?变量名] = 动态变量显示符。