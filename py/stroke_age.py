import pandas as pd
import numpy as np
from pyecharts import options as opts
from pyecharts.charts import Line, Tab
import os

# 常量定义（与其他图表保持一致）
STROKE_COLOR = '#0f4c81'
NO_STROKE_COLOR = '#9bb7d4'


def load_data():
    """加载数据"""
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


def calculate_stroke_risk(df):
    """计算各年龄段中风风险"""
    age_groups = np.arange(0, 100, 5)  # 每5岁一个分组
    risk_data = []

    for i in range(1, len(age_groups)):
        age_min = age_groups[i - 1]
        age_max = age_groups[i]
        group = df[(df['age'] >= age_min) & (df['age'] < age_max)]

        if len(group) > 0:
            risk = group['stroke'].mean() * 100  # 转换为百分比
            risk_data.append({
                'age_range': f"{age_min}-{age_max}",
                'risk': risk,
                'count': len(group)
            })

    return pd.DataFrame(risk_data)


def create_stroke_risk_chart(risk_data):
    """创建中风风险折线图"""
    line = (
        Line(init_opts=opts.InitOpts(width="440px", height="270px"))  # 调整宽高比为3:2
        .add_xaxis(risk_data['age_range'].tolist())
        .add_yaxis(
            "中风风险(%)",
            risk_data['risk'].round(2).tolist(),
            is_smooth=True,
            color="green",  # 设置线条颜色为白色
            linestyle_opts=opts.LineStyleOpts(width=2),
            label_opts=opts.LabelOpts(is_show=False),
            markpoint_opts=opts.MarkPointOpts(
                data=[
                    opts.MarkPointItem(type_="max", name="最大值"),
                    opts.MarkPointItem(type_="min", name="最小值")
                ]
            )
        )
        .set_global_opts(
            title_opts=opts.TitleOpts(
                title=" ",
                pos_top="1%",  # 标题位置微调
                pos_left="center"
            ),
            xaxis_opts=opts.AxisOpts(
                name="年龄",
                name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 x 轴名称颜色为白色
                axislabel_opts=opts.LabelOpts(
                    rotate=30,
                    font_size=12,  # 调整字体大小
                    margin=10,  # 增加标签间距
                    color="white"  # 设置 x 轴坐标值颜色为白色
                ),
                axisline_opts=opts.AxisLineOpts(
                    linestyle_opts=opts.LineStyleOpts(width=2, color="white")  # 加粗坐标轴线并设置为白色
                )
            ),
            yaxis_opts=opts.AxisOpts(
                name="中风风险(%)",
                name_textstyle_opts=opts.TextStyleOpts(color="white"),  # 设置 y 轴名称颜色为白色
                min_=0,
                max_=max(risk_data['risk'].max() * 1.2, 10),
                axislabel_opts=opts.LabelOpts(
                    formatter="{value}%",
                    font_size=12,  # 调整字体大小
                    color="white"  # 设置 y 轴坐标值颜色为白色
                ),
                axisline_opts=opts.AxisLineOpts(
                    linestyle_opts=opts.LineStyleOpts(width=2, color="white")  # 加粗坐标轴线并设置为白色
                ),
                splitline_opts=opts.SplitLineOpts(
                    is_show=True,
                    linestyle_opts=opts.LineStyleOpts(
                        type_="dashed",
                        opacity=0.8,  # 网格线透明度
                        color="white"  # 设置网格线颜色为白色
                    )
                )
            ),
            toolbox_opts=opts.ToolboxOpts(
                is_show=False,
                feature={
                    "saveAsImage": opts.ToolBoxFeatureSaveAsImageOpts(title="保存图片"),
                    "restore": opts.ToolBoxFeatureRestoreOpts(title="还原"),
                    "dataView": opts.ToolBoxFeatureDataViewOpts(title="数据视图"),
                    "magicType": opts.ToolBoxFeatureMagicTypeOpts(type_=["line", "bar"])
                }
            ),
            datazoom_opts=[ ]
        )
    )
    return line


def main():
    try:
        df = load_data()
        risk_data = calculate_stroke_risk(df)

        chart = create_stroke_risk_chart(risk_data)
        chart.render("stroke_age.html")

    except Exception as e:
        print(f"程序出错: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()