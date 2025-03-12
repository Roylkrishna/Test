<template>
   <div class="form"><form>
  <div class="mb-3">
    <label for="exampleInputEmail1" class="form-label">Username</label>
    <input type="text" class="form-control" placeholder="username">
  </div>
  <div class="mb-3">
    <label for="exampleInputPassword1" class="form-label">Password</label>
    <input type="password" class="form-control" id="exampleInputPassword1" placeholder="password">
  </div>
  <div class="mb-3 form-check">
    <input type="checkbox" class="form-check-input" id="exampleCheck1">
    <label class="form-check-label" for="exampleCheck1">Check me out</label>
  </div>
  <div class="d-flex justify-content-center mt-3">
            <button type="submit" class="btn btn-primary">Login</button>
        </div>
  </form>
</div>
</template>

<script>
export default {
    name:"user_login",

}
</script>

<style>

</style>