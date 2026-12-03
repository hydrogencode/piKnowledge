title: Dashboards with Grafana and a time series database
keywords: grafana, influxdb, dashboard, grafik paneli, monitoring, metrics, telegraf
1. Install InfluxDB or Prometheus to store measurements and Grafana to show them (official ARM packages or containers).
2. Send data with Telegraf, a script, or Node-RED.
3. In Grafana add the data source, then build panels with queries.
4. Set data retention so the disk does not fill.
Pitfalls: unbounded data growth; heavy RAM use on 1 GB Pis.
