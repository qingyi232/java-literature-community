package com.literary.vo;

import lombok.Data;
import java.time.LocalDate;

@Data
public class SignVO {
    private Boolean isSignedToday;
    private Integer continuousDays;
    private Integer totalDays;
    private LocalDate lastSignDate;
}
