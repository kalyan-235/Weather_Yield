import React,{useEffect,useState} from 'react';
export function useData(fn){const[d,S]=useState(null),[e,E]=useState(''),[l,L]=useState(true);useEffect(()=>{let ok=true;fn().then(x=>ok&&S(x)).catch(x=>ok&&E(x.message)).finally(()=>ok&&L(false));return()=>{ok=false}},[]);return{d,e,l}}
export function Title({k,t,s}){return <header className="title"><small>{k}</small><h1>{t}</h1><p>{s}</p></header>}
export function Panel({t,s,children}){return <section className="panel"><h2>{t}</h2>{s&&<p>{s}</p>}{children}</section>}
export function Status({l,e}){return l?<p className="muted">Loading…</p>:e?<div className="error">{e}. Check that the backend is running on port 8000.</div>:null}
export function Table({rows,cols}){return <div className="tablebox"><table><thead><tr>{cols.map(x=><th key={x[0]}>{x[1]}</th>)}</tr></thead><tbody>{rows.map((r,i)=><tr key={i}>{cols.map(x=><td key={x[0]}>{r[x[0]]}</td>)}</tr>)}</tbody></table></div>}
