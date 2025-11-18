from pyecharts import options as opts
from pyecharts.charts import Pie

age_groups = ["80岁以上","20岁以下", "20-39岁", "40-59岁", "60-79岁"]
disease_rates = [55,1, 3, 6, 35]

# 定义自定义颜色列表
custom_colors = ["#FF5733", "#33FF57", "#5733FF", "#FF33E4", "#33E4FF"]

pie = (
    Pie(
        init_opts=opts.InitOpts(
            width="470px",   # 控制宽度
            height="280px",  # 控制高度
        )
    )
    .add(
        series_name="患病比例",
        data_pair=[list(z) for z in zip(age_groups, disease_rates)],
        radius="75%",  # 修改为实心饼图
        label_opts=opts.LabelOpts(formatter="{b}: {d}%",
                                  font_size=12,
                                  color="white")
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(
            pos_left="center"
        ),
        legend_opts=opts.LegendOpts(
            orient="vertical",
            pos_bottom="55%",
            pos_right="2%",
            textstyle_opts=opts.TextStyleOpts(
                font_size=14,
                color="white"
            )
        ),
    )
)

pie.render("pie_information.html")