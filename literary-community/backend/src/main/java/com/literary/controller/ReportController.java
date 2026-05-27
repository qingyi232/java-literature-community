package com.literary.controller;

import com.literary.common.Result;
import com.literary.dto.ReportDTO;
import com.literary.service.ReportService;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/report")
@Api(tags = "举报管理")
public class ReportController {

    @Autowired
    private ReportService reportService;

    @PostMapping
    @ApiOperation("提交举报")
    public Result<Void> submit(@RequestBody @Validated ReportDTO dto) {
        reportService.submit(dto);
        return Result.success();
    }
}
