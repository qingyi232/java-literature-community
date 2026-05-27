package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("achievement")
public class Achievement {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private String name;        // 成就名称
    private String description; // 成就描述
    private String icon;        // 成就图标
    private String badge;       // 徽章图片
    
    /**
     * 成就类型：
     * 1-文章数量 2-获赞数量 3-粉丝数量 4-评论数量 5-签到天数
     */
    private Integer type;
    private Integer threshold;  // 达成条件阈值
    private Integer points;     // 成就积分
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
}
