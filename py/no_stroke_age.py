import pandas as pd
import numpy as np
import statsmodels.api as sm
from pyecharts import options as opts
from pyecharts.charts import Line, Scatter, Tab
import os

# 常量定义（与核密度图保持一致）
STROKE_COLOR = '#0f4c81'
NO_STROKE_COLOR = '#9bb7d4'


def load_data():
    """加载数据（与核密度图保持一致）"""
    try:
        data_path = os.path.join(os.path.dirname(__file__), 'static/data/cleaned_data.csv')
        df = pd.read_csv(data_path)
        if df.empty:
            raise ValueError("数据文件为空")
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"数据文件未找到，请检查路径: {data_path}")
    except Exception as e:
        raise Exception(f"数据加载错误: {str(e)}")


def create_regression_chart(stroke_data, no_stroke_data, feature, title):
    """创建带有回归线和散点图的图表"""

    # 计算回归线
    def get_regression_line(data):
        coeffs = np.polyfit(data['age'], data[feature], 1)
        return np.polyval(coeffs, data['age'])

    # 中风人群回归线
    stroke_reg = get_regression_line(stroke_data)
    # 未中风人群回归线
    no_stroke_reg = get_regression_line(no_stroke_data)

    # 创建图表
    chart = (
        Line(init_opts=opts.InitOpts(width="400px", height="350px"))
        # 添加中风人群回归线
        .add_xaxis(stroke_data['age'].tolist())
        .add_yaxis(
            "中风人群回归线",
            stroke_reg.tolist(),
            is_symbol_show=False,
            color=STROKE_COLOR,
            linestyle_opts=opts.LineStyleOpts(width=3)
        )
        # 添加未中风人群回归线
        .add_xaxis(no_stroke_data['age'].tolist())
        .add_yaxis(
            "未中风人群回归线",
            no_stroke_reg.tolist(),
            is_symbol_show=False,
            color=NO_STROKE_COLOR,
            linestyle_opts=opts.LineStyleOpts(width=3)
        )
    )

    # 添加中风人群散点图
    scatter_stroke = (
        Scatter()
        .add_xaxis(stroke_data['age'].tolist())
        .add_yaxis(
            "中风人群散点",
            stroke_data[feature].tolist(),
            symbol_size=8,
            color=STROKE_COLOR,
            label_opts=opts.LabelOpts(is_show=False)  # 隐藏直接显示的标签
        )
    )

    # 合并图表
    chart.overlap(scatter_stroke)

    chart.set_global_opts(
        title_opts=opts.TitleOpts(
            title=title,
            title_textstyle_opts=opts.TextStyleOpts(
                color="white",  # 设置标题字体颜色为白色
                font_size=16  # 缩小标题字体大小，可根据需求调整
            )
        ),
        xaxis_opts=opts.AxisOpts(
            name="年龄",
            name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 x 轴名称颜色为白色
            min_=stroke_data['age'].min(),
            max_=stroke_data['age'].max(),
            axislabel_opts=opts.LabelOpts(interval=5, rotate=30, color="white"),  # 设置 x 轴坐标值颜色为白色
            axisline_opts=opts.AxisLineOpts(linestyle_opts=opts.LineStyleOpts(width=3, color="white")),  # 加粗并设置 x 轴颜色为白色
            splitline_opts=opts.SplitLineOpts(linestyle_opts=opts.LineStyleOpts(color="white"))  # 设置 x 轴网格线颜色为白色
        ),
        yaxis_opts=opts.AxisOpts(
            name=feature,
            name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 y 轴名称颜色为白色
            min_=stroke_data[feature].min(),
            max_=stroke_data[feature].max(),
            axislabel_opts=opts.LabelOpts(is_show=True, color="white"),  # 显示纵坐标值并设置颜色为白色
            axisline_opts=opts.AxisLineOpts(linestyle_opts=opts.LineStyleOpts(width=3, color="white")),  # 加粗并设置 y 轴颜色为白色
            splitline_opts=opts.SplitLineOpts(linestyle_opts=opts.LineStyleOpts(color="white"))  # 设置 y 轴网格线颜色为白色
        ),
        toolbox_opts=opts.ToolboxOpts(
            is_show=True,
            feature={
                "saveAsImage": opts.ToolBoxFeatureSaveAsImageOpts(title="保存图片"),
                "restore": opts.ToolBoxFeatureRestoreOpts(title="还原"),
                "dataView": opts.ToolBoxFeatureDataViewOpts(title="数据视图"),
                "magicType": opts.ToolBoxFeatureMagicTypeOpts(type_=["line", "bar"])
            }
        ),
        datazoom_opts=[ opts.DataZoomOpts(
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
            ) ]
    )
    return chart


def main():
    try:
        df = load_data()
        stroke_data = df[df['stroke'] == 1].sort_values(by='age')
        no_stroke_data = df[df['stroke'] == 0].sort_values(by='age')

        tab = Tab()

        # 葡萄糖水平图表
        glucose_chart = create_regression_chart(
            stroke_data, no_stroke_data,
            'avg_glucose_level',
            "中风人群葡萄糖水平随年龄变化"
        )
        tab.add(glucose_chart, "葡萄糖水平")

        # BMI图表
        bmi_chart = create_regression_chart(
            stroke_data, no_stroke_data,
            'bmi',
            "中风人群BMI随年龄变化"
            
        )
        tab.add(bmi_chart, "BMI")

        tab.render("no_stroke_age.html")

    except Exception as e:
        print(f"程序出错: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
