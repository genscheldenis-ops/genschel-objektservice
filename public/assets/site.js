"use strict";
const menu = document.querySelector(".menu-button");
const nav = document.querySelector("#main-nav");
if (menu && nav) {
  function setMenu(open){nav.classList.toggle("open",open); menu.setAttribute("aria-expanded",String(open));}
  menu.addEventListener("click",()=>setMenu(menu.getAttribute("aria-expanded")!=="true"));
  nav.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>setMenu(false)));
  document.addEventListener("keydown",e=>{if(e.key==="Escape")setMenu(false)});
}
const form = document.querySelector("#request-form");
if (form) {
  form.querySelector('button[type="submit"]').disabled=false;
  form.addEventListener("submit",e=>{
    e.preventDefault();
    if(!form.reportValidity())return;
    const d = new FormData(form);
    const subject = "Reinigungsanfrage – " + d.get("Leistung");
    const message = ["Guten Tag,","", "ich interessiere mich für folgende Reinigungsleistung: "+d.get("Leistung"),"Name / Unternehmen: "+d.get("Name"),"Ort: "+d.get("Ort"),"E-Mail: "+d.get("E-Mail"),"Telefon: "+(d.get("Telefon")||"Nicht angegeben"),"", "Weitere Angaben: "+(d.get("Nachricht")||"Keine"),"", "Mit freundlichen Grüßen",d.get("Name")].join("\n");
    window.location.href = "mailto:"+form.dataset.email+"?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(message);
    document.querySelector("#form-status").textContent="Ihre E-Mail wird im E-Mail-Programm vorbereitet. Bitte senden Sie sie dort ab.";
  });
}
