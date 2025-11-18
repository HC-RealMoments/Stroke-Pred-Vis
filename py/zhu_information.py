from pyecharts import options as opts
from pyecharts.charts import Bar

# 数据准备
years = ["2014", "2015", "2016", "2017", "2018"]
pyll = [61379.5, 60302.50, 60502.5, 62092.5, 65485.00]
pyllr = [7.59, 7.42, 7.49, 7.66, 8.04]

# 创建纵向柱状图
bar = (
    Bar(init_opts=opts.InitOpts(width="450px", height="300px", bg_color="transparent"))
    .add_xaxis(years)
    .add_yaxis(
        "PYLL (人年)",
        pyll,
        yaxis_index=0,
        color="#1E90FF",  # 蓝色
        label_opts=opts.LabelOpts(is_show=False)  # 明确不显示标签
    )
    .add_yaxis(
        "PYLLR (‰)",
        pyllr,
        yaxis_index=1,
        color="#32CD32",  # 绿色
        label_opts=opts.LabelOpts(is_show=False)  # 明确不显示标签
    )
    .extend_axis(
        yaxis=opts.AxisOpts(
            name="PYLLR (‰)",
            type_="value",
            min_=7.4,
            max_=8.1,
            axislabel_opts=opts.LabelOpts(color="white"),
            name_textstyle_opts=opts.TextStyleOpts(color="white"),
            axisline_opts=opts.AxisLineOpts(linestyle_opts=opts.LineStyleOpts(color="white")),
            axistick_opts=opts.AxisTickOpts(is_show=True, linestyle_opts=opts.LineStyleOpts(color="white")),
            splitline_opts=opts.SplitLineOpts(
                is_show=True,
                linestyle_opts=opts.LineStyleOpts(width=2, color="white")  # 加粗网格线
            )
        )
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(title=" ", title_textstyle_opts=opts.TextStyleOpts(color="white")),
        yaxis_opts=opts.AxisOpts(
            name="PYLL (人年)",
            type_="value",
            min_=60000,
            max_=66000,
            axislabel_opts=opts.LabelOpts(color="white"),
            name_textstyle_opts=opts.TextStyleOpts(color="white"),
            axisline_opts=opts.AxisLineOpts(linestyle_opts=opts.LineStyleOpts(color="white")),
            axistick_opts=opts.AxisTickOpts(is_show=True, linestyle_opts=opts.LineStyleOpts(color="white")),
            splitline_opts=opts.SplitLineOpts(
                is_show=True,
                linestyle_opts=opts.LineStyleOpts(width=2, color="white")  # 加粗网格线
            )
        ),
        xaxis_opts=opts.AxisOpts(
            splitline_opts=opts.SplitLineOpts(
                is_show=True,
                linestyle_opts=opts.LineStyleOpts(width=2, color="white")  # 加粗 x 轴网格线
            )
        ),
        legend_opts=opts.LegendOpts(textstyle_opts=opts.TextStyleOpts(color="white")),
        tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="cross"),
    )
)

# 渲染图表（保存为HTML文件）
bar.render("zhu_information.html")