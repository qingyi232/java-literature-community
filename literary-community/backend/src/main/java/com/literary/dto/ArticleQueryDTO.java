package com.literary.dto;

import lombok.Data;

@Data
public class ArticleQueryDTO {
    private Integer page = 1;
    private Integer size = 10;
    private Long circleId;
    private Long categoryId;
    private String keyword;
    private String tag;
    private String orderBy;
}
