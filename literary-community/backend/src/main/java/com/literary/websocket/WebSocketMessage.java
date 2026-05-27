package com.literary.websocket;

import lombok.Data;

@Data
public class WebSocketMessage {
    private String type;    // notification, system
    private Object data;
    private Long timestamp;

    public static WebSocketMessage notification(Object data) {
        WebSocketMessage msg = new WebSocketMessage();
        msg.setType("notification");
        msg.setData(data);
        msg.setTimestamp(System.currentTimeMillis());
        return msg;
    }

    public static WebSocketMessage system(Object data) {
        WebSocketMessage msg = new WebSocketMessage();
        msg.setType("system");
        msg.setData(data);
        msg.setTimestamp(System.currentTimeMillis());
        return msg;
    }
}
