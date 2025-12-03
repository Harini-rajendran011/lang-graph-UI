import { useState } from 'react'


export default function ChatUI(){
const [input, setInput] = useState('')
const [messages, setMessages] = useState([])
const [loading, setLoading] = useState(false)


async function send(){
if(!input.trim()) return
setLoading(true)
setMessages(m => [...m, {from:'user', text: input}])
try{
const res = await fetch('http://localhost:8000/api/query', {
method: 'POST',
headers: {'Content-Type': 'application/json'},
body: JSON.stringify({input})
})
const data = await res.json()
setMessages(m => [...m, {from:'assistant', text: JSON.stringify(data.state)}])
}catch(err){
setMessages(m => [...m, {from:'assistant', text: 'Request failed: '+String(err)}])
}
setInput('')
setLoading(false)
}


return (
<div>
<div className="h-64 overflow-auto border p-3 rounded mb-3">
{messages.map((m,i)=> (
<div key={i} className={m.from==='user'? 'text-right mb-2':'text-left mb-2'}>
<div className={m.from==='user' ? 'inline-block bg-blue-100 px-3 py-1 rounded-lg' : 'inline-block bg-gray-100 px-3 py-1 rounded-lg'}>
{m.text}
</div>
</div>
))}
</div>


<div className="flex gap-2">
<input value={input} onChange={e=>setInput(e.target.value)} placeholder="Type: calc: 2+2 or search: python" className="flex-1 border p-2 rounded" />
<button onClick={send} disabled={loading} className="px-4 py-2 bg-blue-600 text-white rounded">{loading? '...' : 'Send'}</button>
</div>
</div>
)
}