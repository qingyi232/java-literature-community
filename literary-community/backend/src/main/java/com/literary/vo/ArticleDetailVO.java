package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class ArticleDetailVO {
    private Long id;
    private String title;
    private String summary;
    private String content;
    private String coverImage;
    private String tags;
    private Integer viewCount;
    private Integer likeCount;
    private Integer commentCount;
    private Integer collectCount;
    
    private Long userId;
    private String authorName;
    private String authorAvatar;
    private String authorBio;
    private Integer authorFansCount;
    private Boolean isFollowed;
    
    private Long circleId;
    private String circleName;

    private Long categoryId;
    private String categoryName;
    
    private Boolean isLiked;
    private Boolean isCollected;
    
    private LocalDateTime createTime;
    private LocalDateTime updateTime;
}
