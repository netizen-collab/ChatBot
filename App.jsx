import React, { useState, useRef, useEffect } from 'react';
import { Send, Bot, User, Loader2, GraduationCap, MapPin, Phone, BookOpen, ChevronRight } from 'lucide-react';

export default function App() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      sender: 'bot',
      text: "As-salamu alaykum! I am the NUTECH AI Assistant. \n\nI can help you with Admissions, Fee Structures, Academic Programs, and Campus Life. How can I assist you today?"
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Suggested questions for quick access
  const suggestedQuestions = [
    "What is the Fee Structure for CS?",
    "When do Admissions open?",
    "Tell me about Hostel facilities",
    "What are the Merit requirements?"
  ];

  const handleSend = async (textToSend = input) => {
    if (!textToSend.trim()) return;

    // 1. Add User Message
    const userMessage = { id: Date.now(), sender: 'user', text: textToSend };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      // 2. Send to Backend
      const response = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: textToSend }),
      });

      if (!response.ok) throw new Error('Network response was not ok');

      const data = await response.json();

      // 3. Add Bot Response
      const botMessage = { 
        id: Date.now() + 1, 
        sender: 'bot', 
        text: data.response 
      };
      setMessages(prev => [...prev, botMessage]);

    } catch (error) {
      const errorMessage = { 
        id: Date.now() + 1, 
        sender: 'bot', 
        text: "I'm having trouble connecting to the University server. Please ensure the Backend is running on port 8000." 
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-slate-50 font-sans text-slate-800">
      
      {/* --- HEADER --- */}
      <header className="bg-emerald-800 text-white p-4 shadow-lg flex items-center justify-between z-10">
        <div className="flex items-center gap-3">
          <div className="bg-white/10 p-2 rounded-lg">
            <GraduationCap size={28} className="text-emerald-100" />
          </div>
          <div>
            <h1 className="text-xl font-bold tracking-wide">NUTECH AI</h1>
            <p className="text-xs text-emerald-200 font-medium">University for Industry</p>
          </div>
        </div>
        <div className="hidden md:flex gap-4 text-sm text-emerald-100">
          <span className="flex items-center gap-1"><MapPin size={14} /> Sector I-12, Islamabad</span>
          <span className="flex items-center gap-1"><Phone size={14} /> 051-5463983</span>
        </div>
      </header>

      {/* --- MAIN CHAT AREA --- */}
      <main className="flex-1 overflow-y-auto p-4 md:p-6 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')]">
        <div className="max-w-3xl mx-auto space-y-6">
          
          {messages.map((msg) => (
            <div 
              key={msg.id} 
              className={`flex items-start gap-3 ${msg.sender === 'user' ? 'flex-row-reverse' : ''}`}
            >
              {/* Avatar */}
              <div className={`w-10 h-10 rounded-full flex items-center justify-center shrink-0 shadow-sm ${
                msg.sender === 'user' ? 'bg-indigo-600 text-white' : 'bg-emerald-700 text-white'
              }`}>
                {msg.sender === 'user' ? <User size={20} /> : <Bot size={20} />}
              </div>

              {/* Bubble */}
              <div className={`p-4 rounded-2xl shadow-sm max-w-[85%] leading-relaxed whitespace-pre-line text-sm md:text-base ${
                msg.sender === 'user' 
                  ? 'bg-indigo-600 text-white rounded-tr-none' 
                  : 'bg-white border border-slate-200 text-slate-700 rounded-tl-none'
              }`}>
                {msg.text}
              </div>
            </div>
          ))}

          {/* Loading Indicator */}
          {isLoading && (
            <div className="flex items-start gap-3">
              <div className="w-10 h-10 rounded-full bg-emerald-700 flex items-center justify-center shrink-0">
                <Bot size={20} className="text-white" />
              </div>
              <div className="bg-white p-4 rounded-2xl rounded-tl-none border border-slate-200 shadow-sm">
                <div className="flex gap-1">
                  <span className="w-2 h-2 bg-emerald-500 rounded-full animate-bounce"></span>
                  <span className="w-2 h-2 bg-emerald-500 rounded-full animate-bounce [animation-delay:-0.15s]"></span>
                  <span className="w-2 h-2 bg-emerald-500 rounded-full animate-bounce [animation-delay:-0.3s]"></span>
                </div>
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>
      </main>

      {/* --- INPUT AREA --- */}
      <footer className="bg-white border-t border-slate-200 p-4 sticky bottom-0 z-10">
        <div className="max-w-3xl mx-auto space-y-4">
          
          {/* Quick Suggestions (Only show if chat is short) */}
          {messages.length < 4 && (
            <div className="flex gap-2 overflow-x-auto pb-2 scrollbar-hide">
              {suggestedQuestions.map((q, idx) => (
                <button
                  key={idx}
                  onClick={() => handleSend(q)}
                  className="whitespace-nowrap flex items-center gap-2 px-4 py-2 bg-slate-100 hover:bg-emerald-50 text-emerald-800 text-sm font-medium rounded-full border border-slate-200 hover:border-emerald-200 transition-colors"
                >
                  <BookOpen size={14} />
                  {q}
                  <ChevronRight size={14} className="opacity-50" />
                </button>
              ))}
            </div>
          )}

          {/* Input Field */}
          <div className="relative flex items-center gap-2">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
              placeholder="Ask about Fees, Admissions, or Hostels..."
              className="w-full bg-slate-50 border border-slate-300 text-slate-900 rounded-full py-3.5 pl-5 pr-14 focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent shadow-sm transition-all"
              disabled={isLoading}
            />
            <button
              onClick={() => handleSend()}
              disabled={isLoading || !input.trim()}
              className="absolute right-2 p-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-full disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-md"
            >
              {isLoading ? <Loader2 size={20} className="animate-spin" /> : <Send size={20} />}
            </button>
          </div>
          
          <div className="text-center">
             <p className="text-[10px] text-slate-400">Powered by NUTECH Official AI • Estimated Fees 2025-26</p>
          </div>
        </div>
      </footer>
    </div>
  );
}