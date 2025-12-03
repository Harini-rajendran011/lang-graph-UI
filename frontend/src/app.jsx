import ChatUI from './components/ChatUI'


export default function App(){
return (
<div className="min-h-screen bg-gray-50 flex items-center justify-center p-6">
<div className="w-full max-w-2xl bg-white shadow-md rounded-2xl p-6">
<h1 className="text-2xl font-semibold mb-4">LangGraph + Gemini Demo</h1>
<ChatUI />
</div>
</div>
)
}