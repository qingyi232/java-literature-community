package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class ReportVO {
    private Long id;
    private Long userId;
    private String userName;
    private Integer targetType;
    private Long targetId;
    private String targetTitle;
    private String reason;
    private String description;
    private Integer status;
    private String handleResult;
    private LocalDateTime createTime;
}
