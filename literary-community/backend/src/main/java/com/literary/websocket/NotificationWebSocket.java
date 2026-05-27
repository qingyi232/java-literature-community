package com.literary.websocket;

import com.fasterxml.jackson.databind.ObjectMapper;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Component;

import javax.websocket.*;
import javax.websocket.server.PathParam;
import javax.websocket.server.ServerEndpoint;
import java.io.IOException;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

@Slf4j
@Component
@ServerEndpoint("/ws/notification/{userId}")
public class NotificationWebSocket {

    private static final Map<Long, Session> SESSIONS = new ConcurrentHashMap<>();
    private static final ObjectMapper objectMapper = new ObjectMapper();

    @OnOpen
    public void onOpen(Session session, @PathParam("userId") Long userId) {
        SESSIONS.put(userId, session);
        log.info("WebSocket连接建立，用户ID：{}", userId);
    }

    @OnClose
    public void onClose(@PathParam("userId") Long userId) {
        SESSIONS.remove(userId);
        log.info("WebSocket连接关闭，用户ID：{}", userId);
    }

    @OnError
    public void onError(Session session, Throwable error) {
        log.error("WebSocket错误：", error);
    }

    @OnMessage
    public void onMessage(String message, Session session) {
        log.info("收到消息：{}", message);
    }

    /**
     * 发送消息给指定用户
     */
    public static void sendMessage(Long userId, Object message) {
        Session session = SESSIONS.get(userId);
        if (session != null && session.isOpen()) {
            try {
                String json = objectMapper.writeValueAsString(message);
                session.getBasicRemote().sendText(json);
            } catch (IOException e) {
                log.error("发送WebSocket消息失败：", e);
            }
        }
    }

    /**
     * 发送消息给所有在线用户
     */
    public static void broadcast(Object message) {
        try {
            String json = objectMapper.writeValueAsString(message);
            SESSIONS.values().forEach(session -> {
                if (session.isOpen()) {
                    try {
                        session.getBasicRemote().sendText(json);
                    } catch (IOException e) {
                        log.error("广播消息失败：", e);
                    }
                }
            });
        } catch (Exception e) {
            log.error("广播消息失败：", e);
        }
    }

    /**
     * 获取在线用户数
     */
    public static int getOnlineCount() {
        return SESSIONS.size();
    }

    /**
     * 判断用户是否在线
     */
    public static boolean isOnline(Long userId) {
        return SESSIONS.containsKey(userId);
    }
}
