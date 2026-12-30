import React from 'react';
import {NavLink} from 'react-router-dom';
import {Activity,Database,CloudRain,Leaf,ChartColumn,MapPin,FileText} from 'lucide-react';
const nav=[['/','Overview',Activity],['/data','Data Explorer',Database],['/weather','Weather Analysis',CloudRain],['/predict','Yield Prediction',Leaf],['/models','Model Performance',ChartColumn],['/geo','Geospatial Analysis',MapPin],['/reports','Reports',FileText]];
export default function Sidebar({onNavigate}){return <aside className="sidebar"><div className="brand"><span>🌱</span><div><b>Weather Yield</b><small>AGRICULTURAL ANALYTICS</small></div></div><nav>{nav.map(([p,n,I])=><NavLink key={p} to={p} end={p==='/'} onClick={onNavigate}><I size={18}/>{n}</NavLink>)}</nav><div className="foot">Data Science Project<br/>Weather · Yield · Geospatial</div></aside>}
