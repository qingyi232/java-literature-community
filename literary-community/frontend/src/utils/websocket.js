import { ElNotification } from 'element-plus'

let ws = null
let reconnectTimer = null
let heartbeatTimer = null

export function connectWebSocket(userId) {
  if (ws && ws.readyState === WebSocket.OPEN) {
    return
  }

  const wsUrl = `ws://${window.location.hostname}:8080/ws/notification/${userId}`
  ws = new WebSocket(wsUrl)

  ws.onopen = () => {
    console.log('WebSocket连接成功')
    startHeartbeat()
  }

  ws.onmessage = (event) => {
    try {
      const message = JSON.parse(event.data)
      handleMessage(message)
    } catch (e) {
      console.error('解析WebSocket消息失败', e)
    }
  }

  ws.onclose = () => {
    console.log('WebSocket连接关闭')
    stopHeartbeat()
    // 5秒后重连
    reconnectTimer = setTimeout(() => {
      connectWebSocket(userId)
    }, 5000)
  }

  ws.onerror = (error) => {
    console.error('WebSocket错误', error)
  }
}

export function disconnectWebSocket() {
  if (reconnectTimer) {
    clearTimeout(reconnectTimer)
  }
  stopHeartbeat()
  if (ws) {
    ws.close()
    ws = null
  }
}

function startHeartbeat() {
  heartbeatTimer = setInterval(() => {
    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify({ type: 'ping' }))
    }
  }, 30000)
}

function stopHeartbeat() {
  if (heartbeatTimer) {
    clearInterval(heartbeatTimer)
    heartbeatTimer = null
  }
}

function handleMessage(message) {
  if (message.type === 'notification') {
    const data = message.data
    ElNotification({
      title: '新消息',
      message: `${data.senderName} ${data.content}`,
      type: 'info',
      duration: 5000
    })
  }
}
