截止1.19.*，by 海藻怡


# 边境战争决议组
# 文件位置：common/decisions/categories/TAG_border_category.txt
TAG_border_category = {
    allowed = { original_tag = TAG }
    icon = generic_war
    #picture = GFX_decision_category_yunyindijueyi
    priority = 1101 #决议组显示优先级，越高越往上
    visible_when_empty = no #决议组没有决议时是否显示
    visible = { #可见条件
        has_capitulated = no
    }
}



# 文件位置：common/decisions/TAG_border_war_decisions.txt
TAG_border_category = {

    #以罗马尼亚为例，在比萨拉比亚向苏联巴尔塔-蒂拉斯波尔发起边境战争
    # 决议1：发起边境战争
    TAG_declare_border_war = {
        icon = border_war
        cost = 50   #花费50政治点
        visible = { #决议可见条件
            tag = TAG
            NOT = {
                has_country_flag = TAG_border_war_finished #可选：没有正在进行边境战争
            }
        }
        available = {   #决议执行条件
            tag = TAG
            has_political_power > 49    #大于49政治点
            has_war = no
            has_border_war = no #是否正在进行边境战争
            #目标省份判定条件
            834 = {
                owner = {   #834省份拥有国
                    exists = yes    #此国存在
                    NOT = {
                        has_war_with = ROOT #不与本国在战争中
                    }
                    NOT = {
                        has_border_war_with = ROOT  #不与本国在边境战争
                    }
                }
            }
        }
        #可选：高亮目标省份
        highlight_states = {
            highlight_state_targets = {
                state = 834 #巴尔塔-蒂拉斯波尔
            }
        }
        # --- AI权重 ---
        ai_will_do = {
            base = 0
            modifier = {
                add = 10
                has_political_power > 100
            }
        }
        fire_only_once = yes #是否只能执行一次
        #days_re_enable = 7 #决议冷却天数，搭配多次执行使用

        #days_remove = 60 #执行天数
        #modifier = { #执行天数期间的修正
        #    political_power_gain = -0.10
        #}

        #remove_effect #执行天数效果
        complete_effect = {
            set_country_flag = TAG_border_sov_war_active    #打个标记：罗马尼亚正在与苏联打边境战争
            set_country_flag = TAG_border_war_finished      #打个标记：正在进行边境战争

            # 启动边境战争
            start_border_war = {
                change_state_after_war = no #边境战争胜利后是否获得目标省份，不明确是否双方胜利都会获得对方的省份。
                combat_width = 60   #战场宽度
                minimum_duration_in_days = 30   #战斗多少时间，没到天数一直战斗

                # 进攻方
                attacker = {
                    state = 78  #进攻方从哪个州发起，必须和防守方州接壤，否则静默失败
                    num_provinces = 3   #此州几个小地块有师。最好看相接壤小地块有几个再做决定。如果1，那么师全在一个小地块上
                    modifier = 0.4  #战斗修正，加突破/防御，软/硬
                    dig_in_factor = 0 # 堑壕系数，进攻方不吃堑壕修正，1=正常。不写此代码即默认
                    terrain_factor = 0.3 # 地形修正，1=正常。不写此代码即默认

                    #国家作用域
                    on_win = TAG_border_war.1           # 进攻方赢了 → 触发事件1。必写，用事件给省份，因为不确定change_state_after_war具体效果如何，稳定就与原版相同胜利事件给省份。
                    on_lose = TAG_border_war.2          # 进攻方输了 → 触发事件2。可选，如果不想用失败效果则不用写
                    on_cancel = TAG_border_war.3        # 被调停/取消 → 触发事件3。可选，如果不想用终止则不用写

                    # 选哪个将领来打边境战争，评分高的优先。可选，不写也会随机将领
                    leader_score = {
                        base = 1        #基础权重1
                        modifier = {    #将领技能大于2，权重x5
                            skill > 2
                            factor = 5
                        }
                        modifier = {    #将领技能大于3，权重x10
                            skill > 3
                            factor = 10
                        }
                        modifier = {
                            skill > 4   #将领技能大于4，并且有沙漠之狐特质，权重x30
                            has_trait = desert_fox
                            factor = 30
                        }
                    }
                }

                # === 防守方：敌方（州834）===
                defender = {
                    state = 834 #防守方省份，必须与进攻方省份接壤
                    num_provinces = 3 #此州几个小地块有师
                    modifier = 0.4  #战斗修正
                    dig_in_factor = 0 # 堑壕系数，1=正常。防守方堑壕修正。不写此代码即默认
                    terrain_factor = 0 # 地形修正，1=正常。不写此代码即默认

                    #国家作用域
                    on_win = TAG_Dec.19         # 防守方赢了触发什么事件。可选，如果不想防守方赢了会有任何效果，那么就不用写
                    on_lose = TAG_Dec.20        # 敌方输了触发什么事件。可选，如果不想用失败效果则不用写
                    on_cancel = TAG_Dec.21      # 被调停取消触发什么事件。可选，如果不想用终止则不用写

                    # 选哪个将领来打边境战争，评分高的优先。可选，不写也会随机将领
                    leader_score = {
                        base = 1    #基础权重1
                        modifier = {    #将领技能大于2，权重x5
                            skill > 2
                            factor = 5
                        }
                        modifier = {    #将领技能大于3，权重x10
                            skill > 3
                            factor = 10
                        }
                        modifier = {
                            skill > 4   #将领技能大于4，并且有沙漠之狐特质，权重x30
                            has_trait = desert_fox
                            factor = 30
                        }
                    }
                }
            }
        }
    }

    # 决议2：调停边境战争（主动停战）
    # 打了一半不想打了，用这个强制取消
    TAG_mediator_border_war = {
        icon = border_war
        visible = {
            tag = TAG
            has_country_flag = TAG_border_war_finished   # 只有正在打边境战争才显示
        }
        available = {
            tag = TAG
            has_country_flag = TAG_border_sov_war_active   # 与苏联在边境战争
        }
        # 高亮双方两个州
        highlight_states = {
            highlight_state_targets = {
                state = 78                              # 【我方进攻州】
                state = 834                             # 【敌方防守州】
            }
        }
        fire_only_once = yes #是否只能执行一次
        ai_will_do = {
            factor = 0
        }

        #days_re_enable = 7 #决议冷却天数，搭配多次执行使用

        #days_remove = 60 #执行天数
        #modifier = { #执行天数期间的修正
        #    political_power_gain = -0.10
        #}

        #remove_effect #执行天数效果
        complete_effect = {
            # 取消边境战争 = 必须指定attacker和defender是哪两个州
            # 取消后会自动触发on_cancel事件
            cancel_border_war = {
                attacker = 78                           # 【进攻方州ID = 对应attacker的state】
                defender = 834                          # 【防守方州ID = 对应defender的state】
            }
            clr_country_flag = TAG_border_sov_war_active    # 清除与苏联在边境战争
            clr_country_flag = TAG_border_war_finished    # 正在进行边境战争
        }
    }
}




# ============================================================
# 边境战争完整模板 - 事件文件
# 文件位置：events/TAG_border_war_events.txt
# ============================================================

add_namespace = TAG_border_war


# ============================================================
# 【进攻方事件：我方视角】
# ============================================================

# ------------------------------------------------------------
# 【事件1：我方边境战争胜利】
# 触发时机：attacker.on_win = TAG_border_war.1
# 触发方：我方（ROOT = 我方国家）
# ------------------------------------------------------------
country_event = {
    id = TAG_border_war.1
    title = TAG_border_war.1.t
    desc = TAG_border_war.1.d
    picture = GFX_report_event_tur_sultan_in_istanbul

    is_triggered_only = yes                       # 只能被脚本触发

    # 打完清理标记
    immediate = {
        clr_country_flag = TAG_border_sov_war_active    # 清除与苏联在边境战争
        clr_country_flag = TAG_border_war_finished      # 清除正在进行边境战争
    }

    option = {
        name = TAG_border_war.1.a

        # 胜利奖励
        add_political_power = 75                   # 政治点数 +75
        add_war_support = 0.10                     # 战争支持度 +10%
        army_experience = 25                       # 陆军经验 +25
        add_stability = 0.05                       # 稳定度 +5%
        add_manpower = -500                        # 人力-500

        # 转移目标州834到我方
        834 = {
            transfer_state = ROOT
        }
    }
}

# 【事件2：我方边境战争失败】
# 触发时机：attacker.on_lose = TAG_border_war.2
# 触发方：我方（ROOT = 我方国家）
country_event = {
    id = TAG_border_war.2
    title = TAG_border_war.2.t
    desc = TAG_border_war.2.d
    picture = GFX_report_event_spr_civil_war_faction_defeated

    is_triggered_only = yes

    immediate = {
        clr_country_flag = TAG_border_sov_war_active    # 清除与苏联在边境战争
        clr_country_flag = TAG_border_war_finished      # 清除正在进行边境战争
    }

    option = {
        name = TAG_border_war.2.a

        # 失败惩罚
        add_political_power = -50                  # 政治点数 -50
        add_stability = -0.10                      # 稳定度 -10%
        add_war_support = -0.05                     # 战争支持度 -5%
        add_manpower = -800                        # 人力-800
    }
}

# 【事件3：被调停取消】
# 触发时机：attacker.on_cancel = TAG_border_war.3
# 触发方：我方（ROOT = 我方国家）
country_event = {
    id = TAG_border_war.3
    title = TAG_border_war.3.t
    desc = TAG_border_war.3.d
    picture = GFX_report_event_generic_conference
    is_triggered_only = yes
    immediate = {
        clr_country_flag = TAG_border_sov_war_active    # 清除与苏联在边境战争
        clr_country_flag = TAG_border_war_finished      # 清除正在进行边境战争
    }
    option = {
        name = TAG_border_war.3.a
        add_political_power = -100                  # 政治点-100
        add_manpower = -100                        # 人力-100
    }
}


# ============================================================
# 【防守方事件：敌方视角】
# ============================================================

# ------------------------------------------------------------
# 【事件4：防守方胜利（敌方打赢了）】
# 触发时机：defender.on_win = TAG_border_war.4
# 触发方：敌方国家（ROOT = 敌方）
# ------------------------------------------------------------
country_event = {
    id = TAG_border_war.4
    title = TAG_border_war.4.t
    desc = TAG_border_war.4.d
    picture = GFX_report_event_tur_sultan_in_istanbul
    is_triggered_only = yes
    immediate = {
        clr_country_flag = TAG_border_sov_war_active    # 清除与苏联在边境战争
        clr_country_flag = TAG_border_war_finished      # 清除正在进行边境战争
    }
    option = {
        name = TAG_border_war.4.a
        add_political_power = 40                  # 敌方政治点数 +40
        add_war_support = 0.08                     # 敌方战争支持度 +8%
        army_experience = 15                       # 敌方陆军经验 +15
        add_manpower = -500                        # 人力-1000
        # 转移目标州78到敌方
        78 = {
            transfer_state = ROOT
        }
    }
}


# ------------------------------------------------------------
# 【事件5：防守方失败（敌方输了，丢了州834）】
# 触发时机：defender.on_lose = TAG_border_war.5
# 触发方：敌方国家（ROOT = 敌方）
# ------------------------------------------------------------
country_event = {
    id = TAG_border_war.5
    title = TAG_border_war.5.t
    desc = TAG_border_war.5.d
    picture = GFX_report_event_spr_civil_war_faction_defeated
    is_triggered_only = yes
    immediate = {
        clr_country_flag = TAG_border_sov_war_active    # 清除与苏联在边境战争
        clr_country_flag = TAG_border_war_finished      # 清除正在进行边境战争
    }
    option = {
        name = TAG_border_war.5.a
        add_political_power = -100                  # 敌方政治点数 - 100
        add_war_support = -0.10                     # 敌方战争支持度 -10%
        add_stability = -0.08                       # 敌方稳定度 -8%
        add_manpower = -2000                        # 人力-2000
    }
}


# ------------------------------------------------------------
# 【事件6：防守方被调停取消】
# 触发时机：defender.on_cancel = TAG_border_war.6
# 触发方：敌方国家（ROOT = 敌方）
# ------------------------------------------------------------
country_event = {
    id = TAG_border_war.6
    title = TAG_border_war.6.t
    desc = TAG_border_war.6.d
    picture = GFX_report_event_generic_conference
    is_triggered_only = yes
    immediate = {
        clr_country_flag = TAG_border_sov_war_active    # 清除与苏联在边境战争
        clr_country_flag = TAG_border_war_finished      # 清除正在进行边境战争
    }

    option = {
        name = TAG_border_war.6.a
        add_political_power = -20                  # 政治点数
        add_manpower = -100                        # 人力-100
    }
}



#本地化
l_simp_chinese:
 # ===== 决议类别 =====
 TAG_border_category: "边境战争"

 # ===== 决议1：发动边境战争 =====
 TAG_declare_border_war: "发动边境冲突"
 TAG_declare_border_war_desc: "在边境地区与敌方展开一场有限规模的局部冲突，以军事压力迫使对方让步。"

 # ===== 决议2：调停边境战争 =====
 TAG_mediator_border_war: "调停边境冲突"
 TAG_mediator_border_war_desc: "主动结束当前的边境战争，双方恢复战前状态。"

 # ===== 事件1：我方胜利 =====
 TAG_border_war.1.t: "边境大捷！"
 TAG_border_war.1.d: "我军在[STATE.78]与[STATE.834]冲突中取得了决定性胜利！敌方防线已被突破，我们成功占领了边境[SOV.GetName]的[STATE.834]。前线部队士气大振，这场胜利向全世界展示了我们的军事实力。我们可以进一步扩大胜利果实对[STATE.834]进行占领。"
 TAG_border_war.1.a: "伟大的胜利！"

 # ===== 事件2：我方失败 =====
 TAG_border_war.2.t: "边境失利"
 TAG_border_war.2.d: "我军在在[STATE.78]与[STATE.834]冲突中遭遇了失败。前线部队被迫后撤，装备损失严重，[SOV.GetName]趁机占领[STATE.78]。即使我们谴责[SOV.GetName]不该以占领省份的方式作为赔偿，国内舆论对此表示不满，[ROM.GetRulingParty]威望受到打击。"
 TAG_border_war.2.a: "试探的代价有点大"

 # ===== 事件3：我方被调停 =====
 TAG_border_war.3.t: "边境冲突调停"
 TAG_border_war.3.d: "在国际施压下，我们与[SOV.GetName]同意停火。这场边境冲突以不分胜负告终，白白消耗了我们的政治资本。"
 TAG_border_war.3.a: "好在[SOV.GetLeader]没有进一步索取条件"

 # ===== 事件4：防守方胜利（敌方视角）=====
 TAG_border_war.4.t: "边境防御成功"
 TAG_border_war.4.d: "我们成功击退了[ROM.GetName]的[STATE.78]边境进犯！前线部队英勇作战，守住了国土。这场防御战极大地提升了国内士气。"
 TAG_border_war.4.a: "解放[STATE.78]的工人"

 # ===== 事件5：防守方失败（敌方视角）=====
 TAG_border_war.5.t: "边境防线被突破"
 TAG_border_war.5.d: "[ROM.GetName]在边境冲突中击溃了我们的防线。前线部队损失惨重，被迫后撤。[ROM.GetRulingParty]称[STATE.78]是[STATE.834]先发动的袭击，他们是为了保护[STATE.834]的农民才对其进行保护性占领。"
 TAG_border_war.5.a: "可恶的[ROM.GetName]，我们迟早有一天会加倍奉还！"

 # ===== 事件6：防守方被调停（敌方视角）=====
 TAG_border_war.6.t: "边境冲突停火"
 TAG_border_war.6.d: "在国际调停下，双方达成停火协议。这场边境冲突以平局收场。"
 TAG_border_war.6.a: "[?global.date.GetDateStringNoHourLong]的情况不允许我们冒险"