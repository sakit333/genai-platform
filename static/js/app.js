// AI Chat Function

async function sendChat(){

const prompt=document.getElementById("chatPrompt").value.trim()
const responseBox=document.getElementById("chatResponse")

if(!prompt){
responseBox.innerHTML="Please enter a prompt."
return
}

responseBox.innerHTML="Thinking..."

try{

const response=await fetch("/chat/",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({prompt:prompt})
})

const data=await response.json()

let text=data.response

/* detect code blocks */

const codeRegex=/```(.*?)```/gs

let formatted=text.replace(codeRegex,(match,code)=>{

return `
<button class="copy-btn" onclick="copyCode(this)">Copy</button>
<pre class="code-block"><code>${code.trim()}</code></pre>
`

})

responseBox.innerHTML=formatted

}catch(error){

responseBox.innerHTML="Error contacting AI."

}

}


// AI Website Generator

async function generateSite(){

const promptInput = document.getElementById("sitePrompt")
const resultDiv = document.getElementById("siteResult")

const prompt = promptInput.value.trim()

if(!prompt){
resultDiv.innerHTML = "Please describe the website you want."
return
}

resultDiv.innerHTML = "Generating website... please wait."

try{

const response = await fetch("/website/generate",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({prompt:prompt})
})

if(!response.ok){
throw new Error("API request failed")
}

const data = await response.json()

resultDiv.innerHTML = `
<a class="preview-btn" href="${data.preview_url}" target="_blank">
Open Generated Website
</a>
`

}catch(error){

resultDiv.innerHTML = "Error generating website."

}

}

function copyCode(button){

let code=button.nextElementSibling.innerText

navigator.clipboard.writeText(code)

button.innerText="Copied!"

setTimeout(()=>{
button.innerText="Copy"
},1500)

}