package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
@TableName("user_sign")
public class UserSign {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long userId;
    private LocalDate signDate;         // 签到日期
    private Integer continuousDays;     // 连续签到天数
    private Integer totalDays;          // 累计签到天数
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
}
