package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("article_draft")
public class ArticleDraft {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long userId;
    private Long articleId;     // 关联的文章ID（编辑时）
    
    private String title;
    private String content;
    private String summary;
    private String coverImage;
    private String tags;
    private Long circleId;
    private Long categoryId;
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
    
    @TableField(fill = FieldFill.INSERT_UPDATE)
    private LocalDateTime updateTime;
}
