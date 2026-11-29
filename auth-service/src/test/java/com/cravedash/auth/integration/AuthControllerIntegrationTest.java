package com.cravedash.auth.integration;

import com.cravedash.auth.controller.AuthController;
import com.cravedash.auth.dto.AuthResponse;
import com.cravedash.auth.dto.LoginRequest;
import com.cravedash.auth.dto.RegisterRequest;
import com.cravedash.auth.entity.Role;
import com.cravedash.auth.security.JwtUtils;
import com.cravedash.auth.service.AuthService;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.http.MediaType;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import java.util.Map;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

/**
 * INTEGRATION TEST SUITE: AuthController HTTP Endpoint Integration
 * Tests REST request handling, JSON deserialization, HTTP status codes (200, 201, 400, 401),
 * and response payload structure.
 */
class AuthControllerIntegrationTest {

    private MockMvc mockMvc;
    private final ObjectMapper objectMapper = new ObjectMapper();

    // Stub service to avoid Java 25 bytecode proxy limitations
    static class StubAuthService extends AuthService {
        public StubAuthService() {
            super(null, null, null);
        }

        @Override
        public AuthResponse register(RegisterRequest req) {
            return new AuthResponse("mock_jwt", 1L, req.getEmail(), req.getFullName(), req.getRole(), "User registered successfully");
        }

        @Override
        public AuthResponse login(LoginRequest req) {
            if ("wrong".equals(req.getPassword())) {
                throw new IllegalArgumentException("Invalid password credentials");
            }
            return new AuthResponse("valid_token_xyz", 1L, req.getEmail(), "Customer", Role.CUSTOMER, "Login successful");
        }

        @Override
        public String forgotPassword(String email) {
            if ("unknown@cravedash.com".equals(email)) {
                throw new IllegalArgumentException("No account found");
            }
            return "customer123";
        }
    }

    @BeforeEach
    void setUp() {
        JwtUtils jwtUtils = new JwtUtils();
        ReflectionTestUtils.setField(jwtUtils, "jwtSecret", "craveDashSecretSuperKey2026SecureLongStringSoThatHmacSha256WorksProperly123");
        ReflectionTestUtils.setField(jwtUtils, "jwtExpirationMs", 86400000L);

        AuthController authController = new AuthController(new StubAuthService(), jwtUtils);
        mockMvc = MockMvcBuilders.standaloneSetup(authController).build();
    }

    @Test
    @DisplayName("Integration Test: POST /api/auth/register returns 201 Created and AuthResponse")
    void testRegisterEndpoint_Returns201Created() throws Exception {
        RegisterRequest req = new RegisterRequest("rahul@cravedash.com", "Password@123", "Rahul Sharma", Role.CUSTOMER, null);

        mockMvc.perform(post("/api/auth/register")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.token").value("mock_jwt"))
                .andExpect(jsonPath("$.email").value("rahul@cravedash.com"))
                .andExpect(jsonPath("$.role").value("CUSTOMER"));
    }

    @Test
    @DisplayName("Integration Test: POST /api/auth/login returns 200 OK and JWT token")
    void testLoginEndpoint_Returns200OK() throws Exception {
        LoginRequest req = new LoginRequest("customer@cravedash.com", "customer123");

        mockMvc.perform(post("/api/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.token").value("valid_token_xyz"))
                .andExpect(jsonPath("$.email").value("customer@cravedash.com"));
    }

    @Test
    @DisplayName("Integration Test: POST /api/auth/login with invalid credentials returns 401 Unauthorized")
    void testLoginEndpoint_InvalidCredentials_Returns401() throws Exception {
        LoginRequest req = new LoginRequest("customer@cravedash.com", "wrong");

        mockMvc.perform(post("/api/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isUnauthorized())
                .andExpect(jsonPath("$.error").value("Invalid password credentials"));
    }

    @Test
    @DisplayName("Integration Test: POST /api/auth/forgot-password returns 200 OK with recovered password")
    void testForgotPasswordEndpoint_Returns200OK() throws Exception {
        Map<String, String> req = Map.of("email", "customer@cravedash.com");

        mockMvc.perform(post("/api/auth/forgot-password")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.success").value(true))
                .andExpect(jsonPath("$.email").value("customer@cravedash.com"))
                .andExpect(jsonPath("$.password").value("customer123"));
    }
}
