import React from 'react';
import ReactDOM from 'react-dom/client';
import ChatWindow from './components/ChatWindow'; // Import the new ChatWindow component

function App() {
  return (
    <div>
      <h1>AI-Powered Todo Chatbot</h1>
      <ChatWindow /> {/* Use the ChatWindow component */}
    </div>
  );
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
