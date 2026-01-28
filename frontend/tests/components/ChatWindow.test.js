import React from 'react';
import { render, screen } from '@testing-library/react';
import ChatWindow from '../../src/components/ChatWindow';

// Mock the chat_api module to prevent actual API calls during tests
jest.mock('../../src/services/chat_api', () => ({
  sendMessageToBot: jest.fn(() =>
    Promise.resolve({
      response: 'Mock bot response',
      invoked_tools: [],
      conversation_id: 'mock_conv_id',
    })
  ),
}));

test('renders ChatWindow component', () => {
  render(<ChatWindow />);
  const inputElement = screen.getByPlaceholderText(/Type your message.../i);
  expect(inputElement).toBeInTheDocument();
});
