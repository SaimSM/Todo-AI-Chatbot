import React, { useState, useEffect } from 'react';
import { sendMessageToBot } from '../services/chat_api';

const ChatWindow = () => {
  const [messages, setMessages] = useState([]);
  const [inputText, setInputText] = useState('');
  const [conversationId, setConversationId] = useState(null);
  const [userId, setUserId] = useState('test_user'); // TODO: Replace with actual authenticated user ID
  const [token, setToken] = useState('your_jwt_token'); // TODO: Replace with actual JWT token
  const [error, setError] = useState(null); // State to hold error messages

  // Mock function to load previous messages (if any) based on conversationId
  // In a real app, this would be an API call
  useEffect(() => {
    // For demonstration, let's assume we retrieve a conversation ID from localStorage
    // or a URL parameter on page load.
    const storedConversationId = localStorage.getItem('currentConversationId');
    if (storedConversationId) {
      setConversationId(storedConversationId);
      // In a real app, you'd fetch messages for this conversation ID
      // For now, just a placeholder message
      setMessages([{ role: 'assistant', content: 'Welcome back! How can I help you?' }]);
    }
  }, []);

  const handleSendMessage = async () => {
    if (inputText.trim() === '') return;

    setError(null); // Clear previous errors
    const newMessage = { role: 'user', content: inputText };
    setMessages((prevMessages) => [...prevMessages, newMessage]);
    setInputText('');

    try {
      const response = await sendMessageToBot(
        userId,
        token,
        newMessage.content,
        conversationId,
      );

      setMessages((prevMessages) => [
        ...prevMessages,
        { role: 'assistant', content: response.response },
      ]);
      setConversationId(response.conversation_id);
      localStorage.setItem('currentConversationId', response.conversation_id); // Store conversation ID

      // Log invoked tools for debugging/demonstration
      if (response.invoked_tools && response.invoked_tools.length > 0) {
        console.log('Invoked Tools:', response.invoked_tools);
        // Optionally display tool invocation in chat for user feedback
        // setMessages((prevMessages) => [...prevMessages, { role: 'system', content: `Tool invoked: ${response.invoked_tools[0].tool_name}` }]);
      }
    } catch (err) {
      setError(err.message); // Set error message
      setMessages((prevMessages) => [
        ...prevMessages,
        { role: 'system', content: `Error: ${err.message}` },
      ]);
    }
  };

  return (
    <div
      style={{
        border: '1px solid #ccc',
        padding: '10px',
        height: '400px',
        display: 'flex',
        flexDirection: 'column',
      }}
    >
      <div style={{ flexGrow: 1, overflowY: 'auto', marginBottom: '10px' }}>
        {messages.map((msg, index) => (
          <div
            key={index}
            style={{ textAlign: msg.role === 'user' ? 'right' : 'left', margin: '5px' }}
          >
            <strong>{msg.role === 'user' ? 'You' : 'Bot'}:</strong> {msg.content}
          </div>
        ))}
        {error && <div style={{ color: 'red', margin: '5px' }}>Error: {error}</div>}
      </div>
      <div style={{ display: 'flex' }}>
        <input
          type="text"
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          onKeyPress={(e) => {
            if (e.key === 'Enter') handleSendMessage();
          }}
          style={{ flexGrow: 1, padding: '5px' }}
          placeholder="Type your message..."
        />
        <button
          onClick={handleSendMessage}
          style={{ marginLeft: '5px', padding: '5px 10px' }}
        >
          Send
        </button>
      </div>
    </div>
  );
};

export default ChatWindow;
