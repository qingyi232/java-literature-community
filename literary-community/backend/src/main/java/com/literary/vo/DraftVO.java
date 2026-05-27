package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class DraftVO {
    private Long id;
    private Long articleId;
    private String title;
    private String content;
    private String summary;
    private String coverImage;
    private String tags;
    private Long circleId;
    private String circleName;
    private Long categoryId;
    private String categoryName;
    private LocalDateTime createTime;
    private LocalDateTime updateTime;
}
