// Grupo inventado para mostrar maestros.html sin planilla. Se carga como config.js SOLO en la copia de revision; no va en docs/.
window.RUTA={api:""};
window.EJEMPLO=()=>{
  let s=11;const r=()=>(s=s*16807%2147483647)/2147483647,D=x=>Math.round(Date.parse(x+"T00:00:00Z")/864e5),F=n=>new Date(n*864e5).toISOString().slice(0,10);
  const ini=D("2026-12-26"),hoy=D("2027-01-30"),res=[];
  // apodo, dia en que se sumo, constancia, atraso, acierto, dia en que dejo de jugar
  const G=[["Cóndor",0,1,0,.93],["Luna7",0,.97,.02,.88],["Tatú",0,.9,.1,.8],["Mburucuyá",0,.88,.08,.84],["Yaguareté",0,.8,.2,.78],["Pixel",0,.85,.6,.76],["Brisa",0,.95,.05,.5],["Trueno",0,.8,.1,.75,26],["Lapacho",3,.75,.2,.72],["Colibrí",9,.9,.1,.86],["Ñandu",14,.7,.25,.7],["Eco",20,0,0,0]];
  const duras={"5-0.3":1,"5-2.1":1,"5-3.4":1,"4-1.2":1,"3-4.5":1,"2-3.0":1};
  const alumnos=G.map(([n,d0,con,atr,ac,fin],k)=>{const id="e"+k,on={},sem=[0,0,0,0,0,0];let ult="";
    for(let l=1;l<=6;l++){const mal=[];let falt=0;for(let i=0;i<8;i++){const f=ini+7*(l-1)+i;if(f>hoy)break;const juega=f>=ini+d0&&r()<con*(i===7?.8:1)&&!(fin&&f>=ini+fin)&&!(f===hoy&&r()<.6);
      if(!juega){if(i<7&&f>=ini+d0&&f<hoy)falt++;continue}
      const tarde=i<7&&f<hoy&&r()<atr,fa=[];if(i===1);else if(i<7)for(let b=0,d=i?i-1:0;b<7;b++){if(r()>ac-(duras[l+"-"+d+"."+b]?.45:0))fa.push(d+"."+b)}else for(const x of mal.slice(0,7))if(r()>ac)fa.push(x);if(i<7)mal.push(...fa);
      const ok=i===1?0:7-fa.length,base=i===1?100:20+ok*10+Math.floor(ok*r()*5),pts=tarde?Math.floor(base/2):base+(ok===7?20:0);res.push([id,l,i,ok,pts,tarde?0:1,fa.join(" ")]);if(tarde)falt++;else if(i<7)on[f]=1;sem[l-1]+=pts;const u=F(Math.min(hoy,f+(tarde?1:0)))+" 19:"+(10+Math.floor(r()*49));if(u>ult)ult=u}
      sem[l-1]=Math.max(0,sem[l-1]-10*falt)}
    let f=on[hoy]?hoy:hoy-1,racha=0;while(on[f]){racha++;f--}
    return{id,n,alta:F(ini+d0),racha,ult,sem}});
  return{ok:true,hoy:F(hoy),grupo:"Grupo de ejemplo",t:"2027t1",trimestres:[{id:"2027t1",nombre:"Primer trimestre de 2027",inicio:"2026-12-26",semanas:13}],alumnos,res}};
