package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.common.PageResult;
import com.literary.entity.Notification;
import com.literary.vo.NotificationVO;

public interface NotificationService extends IService<Notification> {
    
    void send(Long userId, Long senderId, Long targetId, Integer type, String content);
    
    PageResult<NotificationVO> getList(Integer page, Integer size);
    
    void markAsRead(Long id);
    
    void markAllAsRead();
    
    Long getUnreadCount();
}
