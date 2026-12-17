![](media/image1.png){width="6.040277777777778in"
height="2.5680555555555555in"}

图书馆代码系列教程

  -------- --------------------------------------------------------------
  题目:    任意底的对数

  类型:    高级代码(HC)
  -------- --------------------------------------------------------------

  ------------------------ ----------------------------------------------
  作者:                    Xc136

  图书馆编号:              

  所属组(选填):            红与白

  完成日期:                2025.06.06

  基于版本:                1.16

  联系方式（选填）:        
  ------------------------ ----------------------------------------------

摘 要

这里提供了一种可以开任意底的对数的方式

**关键词：高级代码；钢铁雄心 4 教程；对数计算；变量计算**

这里需要封装

calculate_ln = {

然后在里面设置好常数（缩放因子越大精度越高）

set_temp_variable = { ln2 = 6931 }        # ln(2) ≈ 0.6931 \* 10000

set_temp_variable = { ln10 = 23026 }      # ln(10) ≈ 2.3026 \* 10000

set_temp_variable = { scale_factor = 10000 } \# 缩放因子

将要用的变量设定好（这里要从外部设定input_value）

set_temp_variable = { current = input_value }

    set_temp_variable = { exponent = 0 }

    set_temp_variable = { result = 0 }

处理不在【2到0.5】之间的数字（这里if次数越多，能输入的数越大8次能输入小于512的）

if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }  

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \> 2 } }

        divide_temp_variable = { current = 2 }

        add_to_temp_variable = { exponent = 1 }

    }

   

    \# 处理小于1的值

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

    if = {

        limit = { check_variable = { current \< 0.5 } }

        multiply_temp_variable = { current = 2 }

        subtract_from_temp_variable = { exponent = 1 }

    }

设定一下x值

set_temp_variable = { x = current }

    subtract_from_temp_variable = { x = 1 }

利用泰勒展开得到了

set_temp_variable = { x2 = x }

    multiply_temp_variable = { x2 = x }

   

    \# 计算 x³

    set_temp_variable = { x3 = x2 }

    multiply_temp_variable = { x3 = x }

   

    \# 计算 x⁴

    set_temp_variable = { x4 = x3 }

    multiply_temp_variable = { x4 = x }

   

    set_temp_variable = { x5 = x4 }

    multiply_temp_variable = { x5 = x }

   

    set_temp_variable = { x6 = x5 }

    multiply_temp_variable = { x6 = x }

    set_temp_variable = { x7 = x6 }

    multiply_temp_variable = { x7 = x }

    set_temp_variable = { x8 = x7 }

    multiply_temp_variable = { x8 = x }

    \# 计算各项

    set_temp_variable = { term1 = x }

   

    set_temp_variable = { term2 = x2 }

    divide_temp_variable = { term2 = 2 }

   

    set_temp_variable = { term3 = x3 }

    divide_temp_variable = { term3 = 3 }

   

    set_temp_variable = { term4 = x4 }

    divide_temp_variable = { term4 = 4 }

    set_temp_variable = { term5 = x5 }

    divide_temp_variable = { term5 = 5 }

    set_temp_variable = { term6 = x6 }

    divide_temp_variable = { term6 = 6 }

    set_temp_variable = { term7 = x7 }

    divide_temp_variable = { term7 = 7 }

    set_temp_variable = { term8 = x8 }

    divide_temp_variable = { term8 = 8 }

   

    \# 组合各项

    set_temp_variable = { result = term1 }

    subtract_from_temp_variable = { result = term2 }

    add_to_temp_variable = { result = term3 }

    subtract_from_temp_variable = { result = term4 }

    add_to_temp_variable = { result = term5 }

    subtract_from_temp_variable = { result = term6 }

    add_to_temp_variable = { result = term7 }

    subtract_from_temp_variable = { result = term8 }

这个答案就是只有一部分的结果

要加上前面计数的指数

multiply_temp_variable = { result = scale_factor }

    set_temp_avriable = { exp_part = exponent }

    multiply_temp_variable = { exponent = ln2 }

    add_to_temp_variable = { result = exponent }

最后把缩放因子去掉

divide_temp_variable = { result = scale_factor }

这样就得到了一个可以开以e为底的对数的代码

接着利用logx/y=lnx/lny

calculate_log_base = {

    \# 计算ln(input_value)

    set_temp_variable = { save_base = base } \# 保存base

    set_temp_variable = { input_value = input_value_log_base }

    calculate_ln = yes

    set_temp_variable = { ln_input = result }

   

    \# 计算ln(base)

    set_temp_variable = { input_value = save_base }

    calculate_ln = yes

    set_temp_variable = { ln_base = result }

   

    \# 计算 log_base(input_value) = ln(input_value) / ln(base)

    set_temp_variable = { result_log_base = ln_input }

    divide_temp_variable = { result_log_base = ln_base }

}

将x与y代如刚刚的封装里，就可以计算任意底的对数了
