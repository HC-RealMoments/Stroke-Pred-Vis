document.addEventListener('DOMContentLoaded', () => {
    // 获取表单和结果元素
    const form = document.getElementById('riskForm');
    const resultDisplay = document.getElementById('resultDisplay');
    const loadingIcon = document.getElementById('loading');

    // 表单提交事件处理
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        try {
            // 显示加载状态
            loadingIcon.classList.remove('d-none');
            resultDisplay.innerHTML = '<div class="text-muted">处理中...</div>';

            // 收集表单数据
            const formData = new FormData(form);

            // 发送预测请求
            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });

            // 处理响应
            if (!response.ok) throw new Error(await response.text());

            const data = await response.json();

            // 更新结果展示
            resultDisplay.innerHTML = `
                <div class="${data.risk_level === '高风险' ? 'text-danger' : 'text-success'} fs-1">
                    ${data.risk_score}%
                </div>
                <div class="fs-3 mt-2 ${data.risk_level === '高风险' ? 'text-danger' : 'text-success'}">
                    ${data.risk_level}
                </div>
                <div class="mt-3">
                    <h6>关键风险因素：</h6>
                    <ul class="list-unstyled">
                        ${Object.entries(data.feature_importance).map(([key, val]) => `
                            <li><strong>${key}:</strong> ${val}</li>
                        `).join('')}
                    </ul>
                </div>
            `;

        } catch (error) {
            // 显示错误信息
            resultDisplay.innerHTML = `
                <div class="alert alert-danger">
                    <h4 class="alert-heading">预测失败</h4>
                    <p>${error.message || '服务器处理请求时发生错误'}</p>
                    <button type="button" class="btn btn-outline-danger" onclick="location.reload()">
                        重新尝试
                    </button>
                </div>
            `;
        } finally {
            // 隐藏加载状态
            loadingIcon.classList.add('d-none');
        }
    });
});