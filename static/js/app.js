document.querySelectorAll(".nav").forEach(link=>link.addEventListener("click",()=>{document.querySelectorAll(".nav").forEach(x=>x.classList.remove("active"));link.classList.add("active")}));
