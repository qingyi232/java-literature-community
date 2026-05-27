package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class NotificationVO {
    private Long id;
    private Integer type;
    private String content;
    private Integer isRead;
    
    private Long senderId;
    private String senderName;
    private String senderAvatar;
    
    private Long targetId;
    private String targetTitle;  // 文章标题
    
    private LocalDateTime createTime;
}
