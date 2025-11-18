import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import make_pipeline
import pickle
import os

# ====== 数据加载部分 ======
try:
    data = pd.read_csv(r"data\stoke data.csv")
except FileNotFoundError:
    print("指定的 CSV 文件未找到，请检查文件路径。")
except Exception as e:
    print(f"读取文件时发生错误: {e}")
else:
    def clean_data(data):
        """增强的数据清洗函数"""
        # 数据质量报告
        print("原始数据统计:")
        print(data.info())
        print("\n缺失值统计:")
        print(data.isnull().sum())

        # 处理缺失值
        numeric_cols = ['age', 'bmi', 'avg_glucose_level']
        for col in numeric_cols:
            data[col] = data[col].fillna(data[col].median())

        # 处理分类变量空值
        categorical_cols = ['Residence_type', 'smoking_status']
        for col in categorical_cols:
            data[col] = data[col].fillna('Unknown')

        # 过滤异常值
        df = data[
            (data['age'].between(0, 100)) &
            (data['avg_glucose_level'] <= 300) &
            (data['bmi'].between(0, 50))
            ]

        # 清洗后数据质量报告
        print("\n清洗后数据统计:")
        print(df.info())
        return data


    # 调用数据清洗函数
    df = clean_data(data)

    # 保存为 CSV 文件
    try:
        output_path = r"data\cleaned_stoke_data.csv"
        df.to_csv(output_path, index=False)
        print(f"清洗后的数据已成功保存到 {output_path}")
    except PermissionError:
        print("没有权限保存文件，请检查文件路径和权限。")
    except Exception as e:
        print(f"保存文件时发生错误: {e}")


def feature_engineering(df):
    numeric_features = ['age', 'hypertension', 'heart_disease', 'avg_glucose_level', 'bmi']
    categorical_features = ['gender', 'ever_married', 'work_type', 'Residence_type', 'smoking_status']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(
                categories=[
                    ['Female', 'Male'],         
                    ['No', 'Yes'],              
                    ['Private', 'Self-employed', 'Govt_job', 'Never_worked'],  # 扩展工作类型
                    ['Urban', 'Rural'],        
                    ['never smoked', 'formerly smoked', 'smokes', 'Unknown']  # 完整吸烟状态
                ],
                drop='first',
                handle_unknown='ignore'
            ), categorical_features)
        ],
        remainder='drop',
        verbose_feature_names_out=True  # 必须启用特征名输出
    )
    return preprocessor


def train_model(df):
    """模型训练函数"""
    # 分割特征和目标变量
    X = df.drop(['stroke'], axis=1)
    y = df['stroke'].astype(int)

    # 创建预处理器
    preprocessor = feature_engineering(df)

    # 构建模型管道，加入SMOTE处理不平衡数据
    model = make_pipeline(
        preprocessor,
        SMOTE(random_state=42),
        RandomForestClassifier(
            n_estimators=200,
            class_weight='balanced',
            max_depth=10,
            random_state=42
        )
    )

    # 训练模型
    model.fit(X, y)
    return model, preprocessor  # 同时返回模型和预处理器


if __name__ == "__main__":
    # 执行流程 - 直接使用已经清洗过的df
    model, preprocessor = train_model(df)  # 使用已经清洗过的df而不是再次调用clean_data

    # 保存组件
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)

    with open('preprocessor.pkl', 'wb') as f:
        pickle.dump(preprocessor, f)

    print("模型训练成功！特征维度:", preprocessor.get_feature_names_out().shape[0])