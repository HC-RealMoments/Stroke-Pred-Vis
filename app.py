from flask import Flask, render_template, request, jsonify, send_from_directory
import pandas as pd
import pickle
import numpy as np
import traceback  # 异常追踪模块
from sklearn.ensemble import RandomForestClassifier
import logging
from functools import lru_cache
import time
import os

# 读取数据
df = pd.read_csv(r'static/data/cleaned_stoke_data.csv')

# 初始化Flask应用
app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 模型加载部分
try:
    with open('model/model.pkl', 'rb') as f:
        model = pickle.load(f)
except Exception as e:
    app.logger.warning(f"使用默认模型: {str(e)}")
    model = RandomForestClassifier(
        n_estimators=200,
        class_weight='balanced',
        max_depth=10,
        random_state=42
    )
    model.fit(df.drop('stroke', axis=1), df['stroke'])


@app.route('/static/<path:path>')
def serve_static(path):
    return send_from_directory('static', path)


@app.route('/')
def prediction():
    """路由：返回预测界面"""
    return render_template('prediction.html')


@app.route('/predict', methods=['POST'])
def predict():
    start_time = time.time()
    try:
        required_fields = [
            'age', 'gender', 'hypertension', 'heart_disease',
            'bmi', 'avg_glucose_level', 'smoking_status',
            'work_type', 'Residence_type', 'ever_married'
        ]

        # 获取前端传入的所有字段
        input_data = request.form.to_dict()

        # 检查必填字段
        missing = [field for field in required_fields if field not in input_data]
        if missing:
            return jsonify({'error': f'缺少必要字段: {missing}'}), 400

        # 转换数据类型
        try:
            input_data = {
                'age': float(input_data['age']),
                'gender': input_data['gender'],
                'hypertension': int(input_data['hypertension']),
                'heart_disease': int(input_data['heart_disease']),
                'bmi': float(input_data['bmi']),
                'avg_glucose_level': float(input_data['avg_glucose_level']),
                'smoking_status': input_data['smoking_status'],
                'work_type': input_data['work_type'],
                'Residence_type': input_data['Residence_type'],
                'ever_married': input_data['ever_married']
            }
        except ValueError as e:
            return jsonify({'error': f'数据类型转换错误: {str(e)}'}), 400

        # 确保工作类型取值与前端一致
        if input_data['work_type'] == 'Govt_job':
            input_data['work_type'] = 'Government'

        input_df = pd.DataFrame([input_data])

        # 模型预测部分
        prediction_prob = model.predict_proba(input_df)[0][1]

        # 判断风险等级
        risk_level = "高风险" if prediction_prob > 0.5 else "低风险"
        risk_score = round(prediction_prob * 100, 1)

        # 结果返回部分
        response_time = round((time.time() - start_time) * 1000, 2)
        app.logger.info(f"预测完成，耗时: {response_time}ms")

        return jsonify({
            'prediction': float(prediction_prob),
            'risk_level': risk_level,
            'risk_score': risk_score,
            'feature_importance': {}
        })

    except Exception as e:
        app.logger.error(f"预测错误，请求参数: {input_data}\n{traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500


@lru_cache(maxsize=128)
def predict_cached(processed_data):
    return model.predict_proba(processed_data)[0][1]


if __name__ == '__main__':
    app.run(debug=True)
