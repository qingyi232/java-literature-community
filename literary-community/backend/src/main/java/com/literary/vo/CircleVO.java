package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class CircleVO {
    private Long id;
    private String name;
    private String description;
    private String icon;
    private String coverImage;
    private Integer memberCount;
    private Integer articleCount;
    private Boolean isJoined;
    private LocalDateTime createTime;
}
