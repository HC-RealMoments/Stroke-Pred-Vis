const ctx = document.getElementById('myChart');
const myChart = new Chart(ctx, {
    type: 'bar',
    data: {
        // chart data configuration
    },
    options: {
        // chart options
    }
});

//全国疾病总览
var data = {
    id: 'multipleBarsLines',
    legendBar: ['门诊人数', '门急诊人数'],
    symbol: ' ', //数值是否带百分号        --默认为空 ''
    legendLine: ['环比', '同比'],
    xAxis: ['2023', '2022', '2021', '2020', '2019',
        '2018'
    ],
    yAxis: [
        [95.51, 84.16, 84.72, 77.41, 87.2, 83.08],
        [90.88, 79.80, 80.80, 80.41, 74.05, 79.78]
    ],
    lines: [
        [10, 10, 9, 11, 7, 4],
        [6, 12, 12, 2, 4, 4]
    ],
    barColor: ['#009883', '#e66922'], //柱子颜色 必填参数
    lineColor: ['#fd6665', '#fba73b'], // 折线颜色

}

















