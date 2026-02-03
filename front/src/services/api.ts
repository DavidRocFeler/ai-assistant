const API_URL = 'http://localhost:8000'

export const chatService = {
  async sendMessage(prompt: string) {
    const response = await fetch(`${API_URL}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ prompt })
    })
    return response.json()
  }
}