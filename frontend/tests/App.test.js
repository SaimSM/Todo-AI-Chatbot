import React from 'react';
import { render, screen } from '@testing-library/react';
import App from '../src/App';

test('renders AI-Powered Todo Chatbot title', () => {
  render(<App />);
  const linkElement = screen.getByText(/AI-Powered Todo Chatbot/i);
  expect(linkElement).toBeInTheDocument();
});
