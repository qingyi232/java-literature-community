package com.literary.dto;

import lombok.Data;
import javax.validation.constraints.NotBlank;

@Data
public class ArticleDTO {
    @NotBlank(message = "标题不能为空")
    private String title;
    
    private String summary;
    
    @NotBlank(message = "内容不能为空")
    private String content;
    
    private String coverImage;
    private String tags;
    private Long circleId;
    private Long categoryId;
    private Integer status;
}
