from pyecharts import options as opts
from pyecharts.charts import Radar

# 数据准备
categories = ["脑出血", "其他", "蛛网膜下腔出血", "脑梗死"]
values = [15.46, 6.82,5.00, 72.72]  # 百分比数据

# 雷达图坐标系配置
schema = [
    {"name": category, "max": 100} for category in categories  # 最大值设为100%
]

# 创建雷达图，设置宽度和高度
radar = (
    Radar(init_opts=opts.InitOpts(width="280px", height="240px"))
    .add_schema(
        schema=schema,
        shape="circle",  # 设置雷达图形状为圆形，使其更圆润
        splitarea_opt=opts.SplitAreaOpts(is_show=True, areastyle_opts=opts.AreaStyleOpts(opacity=0.1)),
        textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置字体颜色为白色
    )
    .add(
        series_name="病例占比",
        data=[values],
        color="#1E90FF",  # 线条颜
        areastyle_opts=opts.AreaStyleOpts(
            opacity=0.8,
            color={
                "type": "linear",
                "x": 0,
                "y": 0,
                "x2": 0,
                "y2": 1,
                "colorStops": [
                    {"offset": 0, "color": "rgba(30, 144, 255, 0.8)"},  # 深蓝半透明
                    {"offset": 1, "color": "rgba(135, 206, 250, 0.2)"},  # 浅蓝半透明
                ],
            },
        ),
        linestyle_opts=opts.LineStyleOpts(width=2),
        label_opts=opts.LabelOpts(
            is_show=True,
            formatter="{c}%",  # 显示百分比
            position="left",
            color="white",  # 设置标签颜色为白色
        ),
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(
            title=" ",
            pos_left="center",
            title_textstyle_opts=opts.TextStyleOpts(color="white")  # 设置标题颜色为白色
        ),
        legend_opts=opts.LegendOpts(is_show=False),
        tooltip_opts=opts.TooltipOpts(
            trigger="item",
            position="bottom",  # 关键点：固定悬浮框在底部
            formatter="{a}: {b}<br/>脑梗死:72.72%,脑出血:15.46%,蛛网膜下腔出血:5.00%,其他:6.82%",
            background_color="rgba(0,0,0,0.7)",
            textstyle_opts=opts.TextStyleOpts(color="white"),
        ),
    )
)

# 渲染图表
radar.render("radar.html")