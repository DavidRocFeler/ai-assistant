import { ref, watch, nextTick } from 'vue'
import type { Ref } from 'vue'
import type { Message } from '../types/chat'

export function useChat() {
  const messages: Ref<Message[]> = ref([])
  const newMessage = ref('')
  const isLoading = ref(false)
  const chatMessages = ref<HTMLDivElement | null>(null)
  const errorMessageCount = ref(0) // Contador de mensajes de error

  const sendMessage = async () => {
    if (!newMessage.value.trim() || isLoading.value) return

    try {
      isLoading.value = true
      const messageToSend = newMessage.value
      
      // Añadir mensaje del usuario
      messages.value.push({
        type: 'user',
        content: messageToSend
      })

      // Limpiar el input inmediatamente después de enviar
      newMessage.value = ''

      // Llamada al backend
      const response = await fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          prompt: messageToSend
        })
      })

      const data = await response.json()

      // Añadir respuesta del bot
      messages.value.push({
        type: 'bot',
        content: data.response
      })

      // Reset del contador si la conexión fue exitosa
      errorMessageCount.value = 0

    } catch (error) {
      console.error('Error:', error)
      
      // Incrementar el contador de errores
      errorMessageCount.value++

      let errorMessage = ''

      if (errorMessageCount.value === 1) {
        // Primer mensaje de error - Guía completa
        errorMessage = `Hello, I'm Grodevai Assistant, created by David Roc Feler.

I will guide you step by step so you can run this app on your local computer:

**Step 1:** Open an integrated terminal on your computer and run this command:
\`\`\`bash
git clone https://github.com/DavidRocFeler/ai-assistant.git
\`\`\`

**Step 2:** Once the project is cloned, go to the "back" folder and create the .env file with the following information:
\`\`\`
MISTRAL_API_KEY=HereYouWillEnterYourOwnMistralAPIKey
MISTRAL_BASE_URL=https://api.mistral.ai/v1
MISTRAL_MODEL=pixtral-12b-2409
\`\`\`

**Step 3:** Get a Mistral API key at this link: https://console.mistral.ai/api-keys/

**Step 4:** Run the backend with the following commands:
\`\`\`bash
source venv/bin/activate  # To activate the virtual environment
python3 api.py            # To run the backend and connect to the Mistral API
\`\`\`

Don't forget to install Python on your computer to run the backend. Download it here: https://www.python.org/downloads/

**Step 5:** Once you complete this process, my brain will be connected and I can help you with whatever you need!`
      } else {
        // Segundo mensaje en adelante
        errorMessage = "Oops, I think you haven't connected the Mistral API key correctly yet. Please try again!"
      }

      messages.value.push({
        type: 'bot',
        content: errorMessage
      })
    } finally {
      isLoading.value = false
    }
  }

  const scrollToBottom = () => {
    if (chatMessages.value) {
      chatMessages.value.scrollTop = chatMessages.value.scrollHeight
    }
  }

  watch(messages, () => {
    nextTick(() => {
      scrollToBottom()
    })
  }, { deep: true })

  return {
    messages,
    newMessage,
    isLoading,
    chatMessages,
    sendMessage
  }
}