package com.literary.dto;

import lombok.Data;
import javax.validation.constraints.NotBlank;

@Data
public class CircleDTO {
    @NotBlank(message = "圈子名称不能为空")
    private String name;
    
    private String description;
    private String icon;
    private String coverImage;
}
