from pyecharts.charts import Line
from pyecharts import options as opts

# 数据定义
years = ["2014", "2015", "2016", "2017", "2018"]
urban_rate = [8.54, 8.68, 10.52, 10.69, 11.31]  # 城镇粗死亡率（‰）
rural_rate = [11.42, 11.44, 12.59, 12.39, 13.25]  # 农村粗死亡率（‰）

# 创建折线图
line = (
    Line(init_opts=opts.InitOpts(
        width="470px",
        height="300px",
        bg_color="transparent"))  # 设置背景色
    .add_xaxis(xaxis_data=years)
    .add_yaxis(
        series_name="城镇",
        y_axis=urban_rate,
        symbol="circle",
        color="#1f77b4",
        label_opts=opts.LabelOpts(
            is_show=False,
            formatter="{c}‰",
            color="white"),  # 数据标签白色
        linestyle_opts=opts.LineStyleOpts(width=3)
    )
    .add_yaxis(
        series_name="农村",
        y_axis=rural_rate,
        symbol="diamond",
        color="#2ca02c",
        label_opts=opts.LabelOpts(
            is_show=False,
            formatter="{c}‰",
            color="white"),  # 数据标签白色
        linestyle_opts=opts.LineStyleOpts(width=3)
    )
    .set_global_opts(
        legend_opts=opts.LegendOpts(
            textstyle_opts=opts.TextStyleOpts(color="white")),
        xaxis_opts=opts.AxisOpts(
            name="年份",
            name_textstyle_opts=opts.TextStyleOpts(color="white"),
            axislabel_opts=opts.LabelOpts(color="white")),
        yaxis_opts=opts.AxisOpts(
            name="粗死亡率(‰)",
            name_textstyle_opts=opts.TextStyleOpts(color="white"),
            axislabel_opts=opts.LabelOpts(color="white")),
        tooltip_opts=opts.TooltipOpts(trigger="axis",axis_pointer_type="cross",
            background_color="rgba(0,0,0,0.7)",
            textstyle_opts=opts.TextStyleOpts(color="white")),
        toolbox_opts=opts.ToolboxOpts(is_show=True),
    )
)

# 渲染图表
line.render("line_information.html")
