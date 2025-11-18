import pandas as pd
import numpy as np
from pyecharts import options as opts
from pyecharts.charts import Line, Tab, Grid, Bar
import os
from scipy.stats import gaussian_kde

# 常量定义
STROKE_COLOR = '#0f4c81'
NO_STROKE_COLOR = '#9bb7d4'
NUMERIC_FEATURES = ['age', 'avg_glucose_level', 'bmi']


def load_data():
    """加载数据并进行基本检查"""
    try:
        data_path = os.path.join(os.path.dirname(__file__), 'static/data/cleaned_data.csv')
        df = pd.read_csv(data_path)
        if df.empty:
            raise ValueError("数据文件为空")
        required_columns = NUMERIC_FEATURES + ['stroke']
        if not all(col in df.columns for col in required_columns):
            missing = [col for col in required_columns if col not in df.columns]
            raise ValueError(f"数据文件缺少必要列: {missing}")
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"数据文件未找到，请检查路径: {data_path}")
    except Exception as e:
        raise Exception(f"数据加载错误: {str(e)}")


def create_kde_chart(stroke_data, no_stroke_data, feature):
    """创建单个特征的核密度估计图"""
    # 计算x轴范围（缩小显示范围）
    x_min = min(stroke_data[feature].min(), no_stroke_data[feature].min())
    x_max = max(stroke_data[feature].max(), no_stroke_data[feature].max())
    padding = (x_max - x_min) * 0.1  # 只显示数据范围+10%的边距
    x = np.linspace(x_min - padding, x_max + padding, 100)

    # 计算核密度估计
    kde_stroke = gaussian_kde(stroke_data[feature])
    kde_no_stroke = gaussian_kde(no_stroke_data[feature])

    line = (
        Line(init_opts=opts.InitOpts(width="550px", height="500px"))
        .add_xaxis(x.tolist())  # 移除了round函数，保留原始数值
        .add_yaxis(
            "Stroke",
            kde_stroke(x).tolist(),
            is_smooth=True,
            color=STROKE_COLOR,
            linestyle_opts=opts.LineStyleOpts(width=2),
            label_opts=opts.LabelOpts(is_show=False)  # 不显示数据点标签
        )
        .add_yaxis(
            "No Stroke",
            kde_no_stroke(x).tolist(),
            is_smooth=True,
            color=NO_STROKE_COLOR,
            linestyle_opts=opts.LineStyleOpts(width=2),
            label_opts=opts.LabelOpts(is_show=False)  # 不显示数据点标签
        )
        .set_global_opts(
            title_opts=opts.TitleOpts(title=f"{feature.capitalize()} Distribution"),
            xaxis_opts=opts.AxisOpts(
                name=feature.capitalize(),
                name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 x 轴名称颜色为白色
                splitline_opts=opts.SplitLineOpts(
                    is_show=True,
                    linestyle_opts=opts.LineStyleOpts(color="white")  # 设置 x 轴网格线颜色为白色
                ),
                axislabel_opts=opts.LabelOpts(
                    formatter="{value}",  # 移除了小数位限制
                    is_show=True,
                    color="white"  # 设置 x 轴坐标值颜色为白色
                ),
                axispointer_opts=opts.AxisPointerOpts(
                    is_show=True,
                    label=opts.LabelOpts(formatter="{value}", color="white")  # 设置 x 轴指示器标签颜色为白色
                ),
                axisline_opts=opts.AxisLineOpts(
                    linestyle_opts=opts.LineStyleOpts(color="white")  # 设置 x 轴坐标颜色为白色
                )
            ),
            yaxis_opts=opts.AxisOpts(
                name="Density",
                name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 y 轴名称颜色为白色
                axislabel_opts=opts.LabelOpts(formatter="{value}", is_show=True, color="white"),  # 确保显示y轴数值并设置颜色为白色
                splitline_opts=opts.SplitLineOpts(
                    is_show=True,
                    linestyle_opts=opts.LineStyleOpts(color="white")  # 设置 y 轴网格线颜色为白色
                ),
                axisline_opts=opts.AxisLineOpts(
                    linestyle_opts=opts.LineStyleOpts(color="white")  # 设置 y 轴坐标颜色为白色
                )
            ),
            tooltip_opts=opts.TooltipOpts(
                trigger="axis",
                axis_pointer_type="cross",  # 十字准星指示器
                formatter="{b}<br/>{a0}: {c0}<br/>{a1}: {c1}",  # 自定义提示框格式
                background_color="rgba(255,255,255,0.9)",  # 半透明背景
                border_color="white",
                border_width=1,
                textstyle_opts=opts.TextStyleOpts(color="#333")
            ),
            legend_opts=opts.LegendOpts(
                pos_top="5%",
                selected_mode="multiple"  # 仅保留selected_mode
            ),
            datazoom_opts=[  # 保留滑动块和放大功能
                opts.DataZoomOpts(
                    is_show=True,
                    type_="inside",
                    xaxis_index=[0],
                    range_start=0,
                    range_end=100
                ),
                opts.DataZoomOpts(
                    is_show=True,
                    type_="slider",
                    xaxis_index=[0],
                    pos_top="90%"
                )
            ]
        )
    )
    return line


def create_bar_chart(stroke_data, no_stroke_data, feature):
    """创建条形图比较中风和非中风数据的平均值"""
    bar = (
        Bar()
        .add_xaxis([feature])
        .add_yaxis("Stroke", [stroke_data[feature].mean()], color=STROKE_COLOR)
        .add_yaxis("No Stroke", [no_stroke_data[feature].mean()], color=NO_STROKE_COLOR)
        .set_global_opts(
            title_opts=opts.TitleOpts(title=f"{feature} 平均值比较"),
            yaxis_opts=opts.AxisOpts(name="平均值")
        )
    )
    return bar


def main():
    try:
        df = load_data()
        stroke_data = df[df['stroke'] == 1]
        no_stroke_data = df[df['stroke'] == 0]

        tab = Tab()

        # 工具栏配置保持不变
        toolbox_opts = opts.ToolboxOpts(
            is_show=True,
            feature={
                "saveAsImage": opts.ToolBoxFeatureSaveAsImageOpts(title="保存图片"),
                "restore": opts.ToolBoxFeatureRestoreOpts(title="还原"),
                "dataView": opts.ToolBoxFeatureDataViewOpts(
                    title="数据视图",
                    lang=["数据视图", "关闭", "刷新"]
                ),
                "magicType": opts.ToolBoxFeatureMagicTypeOpts(
                    type_=["line", "bar"]
                )
            }
        )

        # 数值特征比较折线图
        line = (
            Line()
            .add_xaxis(NUMERIC_FEATURES)
            .add_yaxis("Stroke", stroke_data[NUMERIC_FEATURES].mean().round(2).tolist())
            .add_yaxis("No Stroke", no_stroke_data[NUMERIC_FEATURES].mean().round(2).tolist())
            .set_global_opts(
                title_opts=opts.TitleOpts(title=" "),
                yaxis_opts=opts.AxisOpts(name="平均值"),
                toolbox_opts=toolbox_opts
            )
        )
        tab.add(line, "数值特征比较")

        # 只保留三个特征的核密度估计图
        for feature in NUMERIC_FEATURES:
            kde_chart = create_kde_chart(stroke_data, no_stroke_data, feature)
            kde_chart.set_global_opts(toolbox_opts=toolbox_opts)
            tab.add(kde_chart, f"{feature.capitalize()}分布")


        tab.render("nuclear.html")

    except Exception as e:
        print(f"程序出错: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()