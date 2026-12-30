import React, { useState } from 'react';
import { api } from '../services/api';
import { useData, Title, Panel, Status, Table } from '../components/common/Ui';
import {
  ResponsiveContainer,
  LineChart,
  Line,
  CartesianGrid,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  BarChart,
  Bar,
} from 'recharts';

function downloadFile(filename, content, type) {
  const url = URL.createObjectURL(new Blob([content], { type }));
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function csvCell(value) {
  const text = value == null ? '' : String(value);
  return `"${text.replaceAll('"', '""')}"`;
}

export default function Reports() {
  const regions = useData(api.regions);
  const crops = useData(api.crops);
  const trends = useData(api.trends);
  const metrics = useData(api.metrics);
  const [message, setMessage] = useState('');
  const [report, setReport] = useState('');

  const loading = regions.l || crops.l || trends.l || metrics.l;
  const error = regions.e || crops.e || trends.e || metrics.e;

  function exportCsv() {
    if (!regions.d || !crops.d || !metrics.d) {
      setMessage('Report data is not available yet.');
      return;
    }

    const header = [
      'type',
      'name',
      'average_yield_tonnes_ha',
      'average_rainfall_mm',
      'average_temperature_c',
      'mae',
      'rmse',
      'r2',
    ];
    const rows = [
      header,
      ...regions.d.map((item) => [
        'region',
        item.region,
        item.average_yield,
        item.average_rainfall,
        item.average_temperature,
        '',
        '',
        '',
      ]),
      ...crops.d.map((item) => [
        'crop',
        item.crop,
        item.average_yield,
        item.average_rainfall,
        '',
        '',
        '',
        '',
      ]),
      ...Object.entries(metrics.d.metrics || {}).map(([name, values]) => [
        'model',
        name,
        '',
        '',
        '',
        values.mae,
        values.rmse,
        values.r2,
      ]),
    ];

    downloadFile(
      'weather-yield-report.csv',
      rows.map((row) => row.map(csvCell).join(',')).join('\r\n'),
      'text/csv;charset=utf-8',
    );
    setMessage('CSV report exported successfully.');
  }

  function generateReport() {
    if (!regions.d || !crops.d || !trends.d || !metrics.d) {
      setMessage('Report data is not available yet.');
      return;
    }

    const reportText = [
      'WEATHER YIELD ANALYTICS REPORT',
      `Generated: ${new Date().toLocaleString()}`,
      '',
      'MODEL PERFORMANCE',
      `Selected model: ${metrics.d.best_model}`,
      `Training records: ${metrics.d.train_rows}`,
      `Test records: ${metrics.d.test_rows}`,
      '',
      'REGIONAL YIELD SUMMARY',
      ...regions.d.map(
        (item) =>
          `${item.region}: ${item.average_yield} tonnes/ha average yield; ${item.average_rainfall} mm average rainfall; ${item.average_temperature} °C average temperature`,
      ),
      '',
      'CROP SUMMARY',
      ...crops.d.map(
        (item) =>
          `${item.crop}: ${item.average_yield} tonnes/ha average yield across ${item.records} records`,
      ),
      '',
      `Monthly trend data points: ${trends.d.length}`,
      `Data notice: ${metrics.d.data_notice || 'Demonstration dataset'}`,
    ].join('\n');

    setReport(reportText);
    downloadFile('weather-yield-report.txt', reportText, 'text/plain;charset=utf-8');
    setMessage('Report generated successfully.');
  }

  return (
    <>
      <Title
        k="REPORTING & EXPORTS"
        t="Reports"
        s="Generate an analytics summary or export regional, crop and model data."
      />
      <Status l={loading} e={error} />
      <Panel t="Generate and export" s="Reports use the latest data from the Weather Yield API.">
        <div className="report-actions">
          <button type="button" onClick={generateReport} disabled={loading || Boolean(error)}>
            Generate report
          </button>
          <button type="button" onClick={exportCsv} disabled={loading || Boolean(error)}>
            Export CSV
          </button>
        </div>
        {message && <p className="muted" role="status">{message}</p>}
        {report && (
          <pre className="report-preview" aria-label="Generated report">
            {report}
          </pre>
        )}
      </Panel>

      {trends.d && (
        <Panel t="Monthly yield and weather trends" s="Monthly averages across regions and crops.">
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={trends.d}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line
                dataKey="yield_tonnes_ha"
                name="Yield (t/ha)"
                stroke="#159b83"
                strokeWidth={3}
              />
              <Line dataKey="rainfall_mm" name="Rainfall (mm)" stroke="#477fc0" />
            </LineChart>
          </ResponsiveContainer>
        </Panel>
      )}

      {regions.d && (
        <Panel t="Regional yield comparison">
          <ResponsiveContainer width="100%" height={280}>
            <BarChart data={regions.d}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="region" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="average_yield" name="Yield (t/ha)" fill="#159b83" />
            </BarChart>
          </ResponsiveContainer>
          <Table
            rows={regions.d}
            cols={[
              ['region', 'Region'],
              ['average_yield', 'Yield t/ha'],
              ['average_rainfall', 'Rainfall mm'],
              ['average_temperature', 'Temperature °C'],
              ['records', 'Records'],
            ]}
          />
        </Panel>
      )}

      {crops.d && (
        <Panel t="Crop summary">
          <Table
            rows={crops.d}
            cols={[
              ['crop', 'Crop'],
              ['average_yield', 'Yield t/ha'],
              ['average_rainfall', 'Rainfall mm'],
              ['records', 'Records'],
            ]}
          />
        </Panel>
      )}

      {metrics.d && (
        <Panel t="Model performance summary" s={`Selected model: ${metrics.d.best_model}`}>
          <Table
            rows={Object.entries(metrics.d.metrics || {}).map(([name, values]) => ({
              name,
              mae: values.mae.toFixed(3),
              rmse: values.rmse.toFixed(3),
              r2: values.r2.toFixed(3),
            }))}
            cols={[
              ['name', 'Model'],
              ['mae', 'MAE'],
              ['rmse', 'RMSE'],
              ['r2', 'R²'],
            ]}
          />
        </Panel>
      )}
    </>
  );
}
