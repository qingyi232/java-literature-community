package com.literary.controller;

import com.literary.common.Result;
import com.literary.entity.Category;
import com.literary.service.CategoryService;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/category")
@Api(tags = "文章分类")
public class CategoryController {

    @Autowired
    private CategoryService categoryService;

    @GetMapping("/list")
    @ApiOperation("获取所有分类")
    public Result<List<Category>> list() {
        return Result.success(categoryService.getAllCategories());
    }
}
