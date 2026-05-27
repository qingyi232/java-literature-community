package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class AchievementVO {
    private Long id;
    private String name;
    private String description;
    private String icon;
    private String badge;
    private Integer type;
    private Integer threshold;
    private Integer points;
    private Boolean isAchieved;
    private LocalDateTime achievedTime;
    private Integer progress;  // 当前进度
}
