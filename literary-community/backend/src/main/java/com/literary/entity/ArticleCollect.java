package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("article_collect")
public class ArticleCollect {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long userId;
    private Long articleId;
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
}
