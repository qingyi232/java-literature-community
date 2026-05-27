package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;
import java.util.List;

@Data
public class CommentVO {
    private Long id;
    private Long articleId;
    private String content;
    private Integer likeCount;
    
    private Long userId;
    private String userName;
    private String userAvatar;
    
    private Long replyUserId;
    private String replyUserName;
    
    private Boolean isLiked;
    
    private List<CommentVO> children;  // 子评论（楼中楼）
    
    private LocalDateTime createTime;
}
