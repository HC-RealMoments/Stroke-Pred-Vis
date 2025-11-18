from pyecharts.charts import Bar
from pyecharts import options as opts

# 影响因素列表
factors = [
    "年龄增长", "LDL升高", "大量饮酒", "家族史",
    "失眠", "心脏疾病", "血脂异常", "二手烟"
]
# 对应的重要性数值（数量必须与 factors 一致）
importance_values = [0.98, 0.66, 0.58, 0.51, 0.39, 0.27, 0.23, 0.19]  # 补齐到 8 个值

# 初始化 Bar 实例，并设置宽度和高度
bar = Bar(init_opts=opts.InitOpts(width="550px", height="300px"))

# 添加数据（横向条形图的关键：xaxis 放 categories，yaxis 放 values）
bar.add_xaxis(factors)  # X 轴放影响因素名称（实际会显示在 Y 轴）
bar.add_yaxis(
    "占比",
    importance_values,
    label_opts=opts.LabelOpts(position="right", formatter="{c}", color="white"),  # 数值显示在右侧且颜色为白色
    itemstyle_opts=opts.ItemStyleOpts(color="green")  # 设置柱子颜色为绿色
)

# 设置全局选项
bar.set_global_opts(
    # X 轴（实际显示在下方，数值轴）
    xaxis_opts=opts.AxisOpts(
        name="占比",
        name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 x 轴名称颜色为白色
        min_=0,
        max_=1,
        interval=0.2,
        axislabel_opts=opts.LabelOpts(formatter="{value}", color="white"),  # 格式化数值并设置颜色为白色
        axisline_opts=opts.AxisLineOpts(linestyle_opts=opts.LineStyleOpts(color="white")),  # 设置 x 轴线条颜色为白色
        splitline_opts=opts.SplitLineOpts(linestyle_opts=opts.LineStyleOpts(color="white"))  # 设置 x 轴网格线颜色为白色
    ),
    # Y 轴（实际显示在左侧，类别轴）
    yaxis_opts=opts.AxisOpts(
        name="影响因素",
        name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 y 轴名称颜色为白色
        axislabel_opts=opts.LabelOpts(interval=0, color="white"),  # 强制显示所有标签并设置颜色为白色
        axisline_opts=opts.AxisLineOpts(linestyle_opts=opts.LineStyleOpts(color="white")),  # 设置 y 轴线条颜色为白色
        splitline_opts=opts.SplitLineOpts(linestyle_opts=opts.LineStyleOpts(color="white"))  # 设置 y 轴网格线颜色为白色
    ),
    title_opts=opts.TitleOpts(title="影响因素占比分析", title_textstyle_opts=opts.TextStyleOpts(color="white")),  # 设置标题颜色为白色
    tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="shadow"),
)

# 关键：反转坐标轴，使条形图横向显示
bar.reversal_axis()

# 渲染图表
bar.render("factor.html")