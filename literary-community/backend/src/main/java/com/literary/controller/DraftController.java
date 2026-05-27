package com.literary.controller;

import com.literary.common.Result;
import com.literary.dto.DraftDTO;
import com.literary.service.DraftService;
import com.literary.vo.DraftVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/draft")
@Api(tags = "草稿管理")
public class DraftController {

    @Autowired
    private DraftService draftService;

    @PostMapping("/save")
    @ApiOperation("保存草稿（自动保存）")
    public Result<Long> saveDraft(@RequestBody DraftDTO dto) {
        return Result.success(draftService.saveDraft(dto));
    }

    @GetMapping("/{id}")
    @ApiOperation("获取草稿")
    public Result<DraftVO> getDraft(@PathVariable Long id) {
        return Result.success(draftService.getDraft(id));
    }

    @GetMapping("/latest")
    @ApiOperation("获取最新草稿")
    public Result<DraftVO> getLatestDraft() {
        return Result.success(draftService.getLatestDraft());
    }

    @GetMapping("/list")
    @ApiOperation("获取我的草稿列表")
    public Result<List<DraftVO>> getMyDrafts() {
        return Result.success(draftService.getMyDrafts());
    }

    @DeleteMapping("/{id}")
    @ApiOperation("删除草稿")
    public Result<Void> deleteDraft(@PathVariable Long id) {
        draftService.deleteDraft(id);
        return Result.success();
    }
}
