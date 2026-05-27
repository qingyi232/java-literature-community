package com.literary.service.impl;

import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.PageResult;
import com.literary.entity.Article;
import com.literary.entity.Notification;
import com.literary.entity.User;
import com.literary.mapper.ArticleMapper;
import com.literary.mapper.NotificationMapper;
import com.literary.mapper.UserMapper;
import com.literary.service.NotificationService;
import com.literary.utils.UserContext;
import com.literary.vo.NotificationVO;
import com.literary.websocket.NotificationWebSocket;
import com.literary.websocket.WebSocketMessage;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class NotificationServiceImpl extends ServiceImpl<NotificationMapper, Notification> implements NotificationService {

    @Autowired
    private UserMapper userMapper;
    @Autowired
    private ArticleMapper articleMapper;

    @Override
    public void send(Long userId, Long senderId, Long targetId, Integer type, String content) {
        Notification notification = new Notification();
        notification.setUserId(userId);
        notification.setSenderId(senderId);
        notification.setTargetId(targetId);
        notification.setType(type);
        notification.setContent(content);
        notification.setIsRead(0);
        save(notification);
        
        // 通过WebSocket实时推送
        if (NotificationWebSocket.isOnline(userId)) {
            NotificationVO vo = convertToVO(notification);
            NotificationWebSocket.sendMessage(userId, WebSocketMessage.notification(vo));
        }
    }

    @Override
    public PageResult<NotificationVO> getList(Integer pageNum, Integer size) {
        Long userId = UserContext.getUserId();
        Page<Notification> page = new Page<>(pageNum, size);
        
        lambdaQuery()
                .eq(Notification::getUserId, userId)
                .orderByDesc(Notification::getCreateTime)
                .page(page);
        
        List<NotificationVO> records = page.getRecords().stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public void markAsRead(Long id) {
        lambdaUpdate().eq(Notification::getId, id)
                .set(Notification::getIsRead, 1).update();
    }

    @Override
    public void markAllAsRead() {
        Long userId = UserContext.getUserId();
        lambdaUpdate()
                .eq(Notification::getUserId, userId)
                .eq(Notification::getIsRead, 0)
                .set(Notification::getIsRead, 1).update();
    }

    @Override
    public Long getUnreadCount() {
        Long userId = UserContext.getUserId();
        return lambdaQuery()
                .eq(Notification::getUserId, userId)
                .eq(Notification::getIsRead, 0)
                .count();
    }

    private NotificationVO convertToVO(Notification notification) {
        NotificationVO vo = new NotificationVO();
        BeanUtils.copyProperties(notification, vo);
        
        if (notification.getSenderId() != null) {
            User sender = userMapper.selectById(notification.getSenderId());
            if (sender != null) {
                vo.setSenderName(sender.getNickname());
                vo.setSenderAvatar(sender.getAvatar());
            }
        }
        
        if (notification.getTargetId() != null) {
            Article article = articleMapper.selectById(notification.getTargetId());
            if (article != null) {
                vo.setTargetTitle(article.getTitle());
            }
        }
        
        return vo;
    }
}
