import React,{useState} from 'react';
import {api} from '../services/api';
import {useData,Title,Panel,Status,Table} from '../components/common/Ui';
import {ResponsiveContainer,LineChart,Line,CartesianGrid,XAxis,YAxis,Tooltip,Legend,BarChart,Bar,AreaChart,Area} from 'recharts';
export default function Data(){let q=useData(api.quality),p=useData(api.preview);return <><Title k="DATA WORKSPACE" t="Data explorer" s="Inspect cleaned observations and data quality."/><Status l={q.l||p.l} e={q.e||p.e}/>{q.d&&<div className="cards">{[['Rows',q.d.rows],['Columns',q.d.columns],['Missing values',q.d.missing_values],['Duplicate rows',q.d.duplicate_rows]].map(x=><div className="card" key={x[0]}><small>{x[0]}</small><b>{x[1]}</b></div>)}</div>}{p.d&&<Panel t="Dataset preview"><Table rows={p.d} cols={Object.keys(p.d[0]||{}).map(x=>[x,x])}/></Panel>}</>}
