// frontend/src/services/chat_api.js

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const sendMessageToBot = async (userId, token, message, conversationId = null) => {
  try {
    const response = await fetch(`${API_BASE_URL}/${userId}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ message, conversation_id: conversationId }),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to send message to bot');
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Error sending message to bot:', error);
    throw error;
  }
};
