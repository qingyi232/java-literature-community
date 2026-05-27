package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("comment")
public class Comment {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long articleId;     // 文章ID
    private Long userId;        // 评论用户ID
    private Long parentId;      // 父评论ID（楼中楼）
    private Long replyUserId;   // 回复的用户ID
    private Long rootId;        // 根评论ID
    
    private String content;     // 评论内容
    private Integer likeCount;  // 点赞数
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
    
    @TableLogic
    private Integer deleted;
}
