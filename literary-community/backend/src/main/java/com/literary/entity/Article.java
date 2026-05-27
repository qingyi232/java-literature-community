package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("article")
public class Article {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long userId;
    private Long circleId;
    private Long categoryId;
    
    private String title;
    private String summary;     // 摘要
    private String content;     // 文章内容
    private String coverImage;  // 封面图
    private String tags;        // 标签，逗号分隔
    
    private Integer viewCount;      // 浏览量
    private Integer likeCount;      // 点赞数
    private Integer commentCount;   // 评论数
    private Integer collectCount;   // 收藏数
    
    private Integer status;  // 0-草稿 1-已发布 2-审核中
    private Integer isTop;   // 是否置顶
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
    
    @TableField(fill = FieldFill.INSERT_UPDATE)
    private LocalDateTime updateTime;
    
    @TableLogic
    private Integer deleted;
}
