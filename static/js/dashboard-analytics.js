/* Kuvio — Analytics dashboard charts (index.html) */
document.addEventListener('DOMContentLoaded', function () {
  var days = ['Mar 1', 'Mar 3', 'Mar 5', 'Mar 7', 'Mar 9', 'Mar 11', 'Mar 13', 'Mar 15', 'Mar 17', 'Mar 19', 'Mar 21', 'Mar 23', 'Mar 25', 'Mar 27', 'Mar 29'];

  function spark(selector, data, colorIndex) {
    Kuvio.chart(selector, function (p) {
      return {
        chart: { type: 'area', height: 56, sparkline: { enabled: true } },
        series: [{ name: 'Value', data: data }],
        colors: [p[colorIndex]],
        stroke: { width: 2 },
        fill: { type: 'gradient', gradient: { opacityFrom: 0.28, opacityTo: 0, stops: [0, 100] } },
        tooltip: { x: { show: false }, marker: { show: false } },
      };
    });
  }
  spark('#spark-visitors', [31, 40, 36, 51, 49, 62, 58, 71, 68, 80, 77, 92], 0);
  spark('#spark-sessions', [45, 52, 49, 60, 58, 66, 72, 69, 78, 83, 81, 95], 1);
  spark('#spark-conversion', [42, 44, 41, 46, 43, 40, 42, 39, 41, 38, 39, 37], 3);
  spark('#spark-duration', [22, 25, 24, 29, 27, 31, 30, 34, 33, 36, 35, 39], 4);

  Kuvio.chart('#chart-traffic', function (p) {
    return {
      chart: { type: 'area', height: 320 },
      series: [
        { name: 'Visitors', data: [4200, 4850, 4600, 5900, 6400, 6100, 7200, 7900, 7400, 8600, 9100, 8700, 9800, 10400, 11200] },
        { name: 'Sessions', data: [6100, 6900, 6500, 8200, 9000, 8600, 9900, 11000, 10300, 11900, 12800, 12100, 13600, 14500, 15700] },
      ],
      colors: [p[0], p[1]],
      fill: { type: 'gradient', gradient: { opacityFrom: 0.22, opacityTo: 0, stops: [0, 95] } },
      legend: { show: false },
      xaxis: { categories: days, tickAmount: 7 },
      yaxis: { labels: { formatter: function (v) { return v >= 1000 ? (v / 1000).toFixed(0) + 'k' : v; } } },
      tooltip: { shared: true, y: { formatter: function (v) { return v.toLocaleString('en-US'); } } },
    };
  });

  Kuvio.chart('#chart-sources', function (p) {
    return {
      chart: { type: 'donut', height: 210 },
      series: [46, 24, 18, 12],
      labels: ['Organic search', 'Direct', 'Social', 'Referral'],
      colors: [p[0], p[1], p[2], p[3]],
      stroke: { width: 3, colors: [Kuvio.css('--kv-surface')] },
      legend: { show: false },
      plotOptions: {
        pie: {
          donut: {
            size: '74%',
            labels: {
              show: true,
              name: { fontSize: '12px', color: Kuvio.css('--kv-muted'), offsetY: 22 },
              value: { fontSize: '24px', fontWeight: 650, color: Kuvio.css('--kv-fg'), offsetY: -16, formatter: function (v) { return v + '%'; } },
              total: { show: true, showAlways: true, label: 'Total visits', fontSize: '12px', fontWeight: 400, color: Kuvio.css('--kv-muted'), formatter: function () { return '184.9k'; } },
            },
          },
        },
      },
    };
  });

  Kuvio.chart('#chart-devices', function (p) {
    return {
      chart: { type: 'bar', height: 236, stacked: true },
      series: [
        { name: 'Desktop', data: [44, 55, 41, 67, 52, 43, 61] },
        { name: 'Mobile', data: [23, 33, 28, 36, 31, 37, 34] },
        { name: 'Tablet', data: [6, 8, 5, 9, 7, 8, 6] },
      ],
      colors: [p[0], p[1], p[2]],
      plotOptions: { bar: { columnWidth: '42%', borderRadius: 4, borderRadiusApplication: 'end', borderRadiusWhenStacked: 'last' } },
      stroke: { width: 0 },
      xaxis: { categories: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'] },
      legend: { position: 'top', horizontalAlign: 'left' },
      yaxis: { labels: { formatter: function (v) { return v + 'k'; } } },
    };
  });

  Kuvio.chart('#chart-realtime', function (p) {
    return {
      chart: { type: 'bar', height: 110, sparkline: { enabled: true } },
      series: [{ name: 'Users', data: [34, 41, 38, 52, 47, 58, 61, 49, 55, 67, 72, 64, 59, 70, 78, 74, 69, 81, 88, 79, 84, 92, 87, 96] }],
      colors: [p[0]],
      plotOptions: { bar: { columnWidth: '62%', borderRadius: 2 } },
      tooltip: { x: { show: false } },
    };
  });
});
