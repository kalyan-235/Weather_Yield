import React,{useState} from 'react';
import {Routes,Route} from 'react-router-dom';
import {Menu,X} from 'lucide-react';
import Sidebar from './layouts/Sidebar';
import Overview from './pages/OverviewPage';
import Data from './pages/DataPage';
import Weather from './pages/WeatherPage';
import Predict from './pages/PredictPage';
import Models from './pages/ModelsPage';
import Geo from './pages/GeoPage';
import Reports from './pages/ReportsPage';
export default function App(){const[open,S]=useState(false);return <div className="shell"><div className={open?'sidebar-mobile show':'sidebar-mobile'}><Sidebar onNavigate={()=>S(false)}/></div><div className="desktop-sidebar"><Sidebar/></div><main><div className="mobile"><button onClick={()=>S(!open)}>{open?<X/>:<Menu/>}</button><b>Weather Yield</b></div><Routes><Route path="/" element={<Overview/>}/><Route path="/data" element={<Data/>}/><Route path="/weather" element={<Weather/>}/><Route path="/predict" element={<Predict/>}/><Route path="/models" element={<Models/>}/><Route path="/geo" element={<Geo/>}/><Route path="/reports" element={<Reports/>}/><Route path="*" element={<Overview/>}/></Routes><footer>Weather Yield · Educational prototype · Synthetic demo data</footer></main></div>}
