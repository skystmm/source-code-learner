# 常见设计模式参考

## 创建型模式

### 工厂模式 (Factory)
- **识别**: `Factory` 类名, `create()` 方法
- **用途**: 动态创建对象
- **示例**: `EngineFactory.create('default')`

### 单例模式 (Singleton)
- **识别**: `_instance` 属性, `get_instance()` 方法
- **用途**: 全局唯一实例
- **示例**: `Config.get_instance()`

### 建造者模式 (Builder)
- **识别**: `Builder` 类名, 分步骤构建
- **用途**: 复杂对象构建
- **示例**: `RequestBuilder().set_url().set_headers().build()`

## 结构型模式

### 适配器模式 (Adapter)
- **识别**: `Adapter` 类名, 包装现有类
- **用途**: 接口转换
- **示例**: `RedisAdapter` 包装 Redis 客户端

### 装饰器模式 (Decorator)
- **识别**: Python `@decorator` 或类继承
- **用途**: 动态添加功能
- **示例**: `@cache`, `@log`

### 代理模式 (Proxy)
- **识别**: `Proxy` 类名, 控制访问
- **用途**: 访问控制
- **示例**: `APIProxy` 控制 API 调用频率

## 行为型模式

### 观察者模式 (Observer)
- **识别**: `Observer` 类, `subscribe()`, `notify()`
- **用途**: 事件通知
- **示例**: `EventEmitter.emit('change', data)`

### 策略模式 (Strategy)
- **识别**: `Strategy` 类名, 算法选择
- **用途**: 算法可替换
- **示例**: `SortingStrategy` 选择排序算法

### 命令模式 (Command)
- **识别**: `Command` 类名, `execute()` 方法
- **用途**: 操作封装
- **示例**: `SaveCommand.execute()`

### 模板方法模式 (Template Method)
- **识别**: 抽象基类 + 子类实现
- **用途**: 定义算法骨架
- **示例**: `BaseProcessor.process()` 子类实现步骤

## Python 特有模式

### 上下文管理器 (Context Manager)
- **识别**: `__enter__`, `__exit__` 或 `@contextmanager`
- **用途**: 资源管理
- **示例**: `with open('file') as f:`

### 依赖注入 (Dependency Injection)
- **识别**: 构造函数参数传递依赖
- **用途**: 解耦
- **示例**: `Service(db=Database())`