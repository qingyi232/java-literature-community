package com.literary.dto;

import lombok.Data;

@Data
public class DraftDTO {
    private Long id;
    private Long articleId;
    private String title;
    private String content;
    private String summary;
    private String coverImage;
    private String tags;
    private Long circleId;
    private Long categoryId;
}
