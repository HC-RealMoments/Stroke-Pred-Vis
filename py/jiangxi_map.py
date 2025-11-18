from pyecharts import options as opts
from pyecharts.charts import Map
from pyecharts.datasets import register_url

# 1. 注册地图数据 (使用在线地图数据)
# 如果网络问题可以使用本地文件，需要先下载江西地图的JSON文件
try:
    register_url("https://geo.datav.aliyun.com/areas_v3/bound/360000_full.json")
except:
    print("在线地图加载失败，请使用本地文件")
    # 本地文件使用方式：
    # register_url("file:///path/to/jiangxi.json")

# 2. 准备数据 (示例数据)
cities_of_jiangxi = [
    "南昌市", "景德镇市", "萍乡市", "九江市", "新余市",
    "鹰潭市", "赣州市", "吉安市", "宜春市", "抚州市", "上饶市"
]
values = [3, 2, 1, 4, 1, 0, 5, 1, 1, 2, 0]

# 3. 创建地图
jiangxi_map = (
    Map(init_opts=opts.InitOpts(
        width="460px",  # 设置宽度为100%适应容器
        height="660px",  # 设置高度
        bg_color="transparent",  # 背景色
        page_title="江西省地图"  # 页面标题
    ))
    .add(
        series_name="江西省地图示例",
        data_pair=[list(z) for z in zip(cities_of_jiangxi, values)],
        maptype="江西",  # 关键点：使用"江西"作为地图类型
        is_map_symbol_show=False,  # 不显示标记点
        label_opts=opts.LabelOpts(is_show=True),  # 显示地区名称
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(
            pos_left="center",  # 标题居中
            title_textstyle_opts=opts.TextStyleOpts(color="white")  # 设置标题颜色为白色
        ),
        visualmap_opts=opts.VisualMapOpts(
            max_=5,
            min_=0,
            is_piecewise=True,  # 分段显示
            pos_left="left",  # 图例放在左侧
            pos_bottom="bottom",  # 图例放在底部
            textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置图例颜色为白色
            pieces=[
                {"min": 0, "max": 0, "color": "#D4E6FF"},
                {"min": 1, "max": 1, "color": "#99C2FF "},
                {"min": 2, "max": 2, "color": "#5AA0FF  "},
                {"min": 3, "max": 3, "color": "#2D7FF9 "},
                {"min": 4, "max": 4, "color": "#0066CC "},
                {"min": 5, "max": 5, "color": "#0052B4"}
            ]
        ),
        tooltip_opts=opts.TooltipOpts(
            trigger="item",  # 鼠标悬停触发
            formatter="{b}: {c}"  # 显示格式：地区名: 数值
        ),
    )
    .set_series_opts(
        itemstyle_opts={
            "emphasis": {  # 鼠标悬停效果
                "areaColor": "#FF7F50",  # 悬停区域颜色
                "borderColor": "transparent",  # 边框颜色
                "borderWidth": 0  # 边框宽度
            }
        }
    )
)

# 4. 渲染地图
jiangxi_map.render("jiangxi_map.html")  # 生成HTML文件