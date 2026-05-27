package com.literary.controller;

import com.literary.common.PageResult;
import com.literary.common.Result;
import com.literary.service.NotificationService;
import com.literary.vo.NotificationVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/notification")
@Api(tags = "消息通知")
public class NotificationController {

    @Autowired
    private NotificationService notificationService;

    @GetMapping("/list")
    @ApiOperation("获取通知列表")
    public Result<PageResult<NotificationVO>> getList(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(notificationService.getList(page, size));
    }

    @PutMapping("/read/{id}")
    @ApiOperation("标记已读")
    public Result<Void> markAsRead(@PathVariable Long id) {
        notificationService.markAsRead(id);
        return Result.success();
    }

    @PutMapping("/read/all")
    @ApiOperation("全部标记已读")
    public Result<Void> markAllAsRead() {
        notificationService.markAllAsRead();
        return Result.success();
    }

    @GetMapping("/unread/count")
    @ApiOperation("获取未读数量")
    public Result<Long> getUnreadCount() {
        return Result.success(notificationService.getUnreadCount());
    }
}
